#!/usr/bin/env python3
"""Zero dependency validator and tests for the SpecStream Claude Code plugin and skills kit.

    python3 test_plugin.py        (or: python3 -m unittest -v test_plugin)
"""

from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
SKILLS = ["live-web-search", "extract-markdown", "backlinks-and-authority",
          "eu-dora-vendor-audit", "domain-intelligence"]
KNOWN_TOOLS = {"search_web", "read_pages", "list_web_searches", "get_web_search",
               "check_domain_authority", "get_backlinks", "get_anchor_texts",
               "get_site_intelligence", "get_dora_subprocessors"}
HOSTED = "https://api.specstream.ai/mcp"
REPLY_FIELDS = {"read_at"}  # backticked reply fields that look like tool names
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
KEY_RE = re.compile(r"(sk_(live|test)_[A-Za-z0-9]{8,}|ss_[A-Za-z0-9]{20,}|Bearer (?!YOUR_)[A-Za-z0-9_\-]{16,})")
DASHES = ("-", "–", "—")


def load(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def frontmatter(text: str) -> tuple[dict, str]:
    """Split a SKILL.md into its simple `key: value` frontmatter and its body."""
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must open with --- frontmatter")
    head, _, body = text[4:].partition("\n---\n")
    meta = {}
    for line in head.splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip()
    return meta, body


def prose_lines(text: str):
    """Yield prose lines: no frontmatter, code fences, tables or headings; inline code and URLs removed."""
    if text.startswith("---\n"):
        text = text[4:].partition("\n---\n")[2]
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced or line.lstrip().startswith("|") or line.lstrip().startswith("<"):
            continue
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"\]\([^)]*\)", "]", line)
        line = re.sub(r"https?://\S+", "", line)
        line = re.sub(r"\[!\[[^\]]*\][^\]]*\]", "", line)
        yield line


def tools_in(url: str) -> set[str]:
    presets = load("configs/presets.json")["presets"]
    names: set[str] = set()
    for item in parse_qs(urlsplit(url).query).get("tools", [""])[0].split(","):
        names.update(presets.get(item, [item]))
    return names


class Manifests(unittest.TestCase):
    def test_marketplace_schema(self):
        m = load(".claude-plugin/marketplace.json")
        self.assertTrue(NAME_RE.match(m["name"]))
        self.assertIn("name", m["owner"])
        self.assertEqual(len(m["plugins"]), 1)
        p = m["plugins"][0]
        for key in ("name", "source", "description", "version"):
            self.assertTrue(p.get(key), key)
        self.assertEqual(p["source"], "./")

    def test_plugin_schema(self):
        p = load(".claude-plugin/plugin.json")
        self.assertTrue(NAME_RE.match(p["name"]))
        self.assertRegex(p["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(p["license"], "MIT")
        self.assertEqual(p["homepage"], "https://specstream.ai/docs/mcp")

    def test_marketplace_and_plugin_agree(self):
        m = load(".claude-plugin/marketplace.json")["plugins"][0]
        p = load(".claude-plugin/plugin.json")
        self.assertEqual((m["name"], m["version"]), (p["name"], p["version"]))


class McpConfigs(unittest.TestCase):
    def test_hosted_mcp_json(self):
        s = load(".mcp.json")["mcpServers"]
        self.assertEqual(list(s), ["specstream"], "one server only, so no tool is listed twice")
        srv = s["specstream"]
        self.assertEqual(srv["type"], "http")
        self.assertTrue(srv["url"].startswith(HOSTED + "?tools="))
        self.assertEqual(srv["headers"]["Authorization"], "Bearer ${SPECSTREAM_API_KEY}")

    def test_presets_resolve_to_known_tools(self):
        presets = load("configs/presets.json")["presets"]
        self.assertEqual(set(presets), {"search", "extract", "links", "dora"})
        for name, tools in presets.items():
            self.assertTrue(tools, name)
            self.assertLessEqual(set(tools), KNOWN_TOOLS, name)

    def test_every_client_uses_the_same_preset(self):
        default = load("configs/presets.json")["plugin_default"]
        urls = [load(".mcp.json")["mcpServers"]["specstream"]["url"],
                load("configs/cursor/mcp.json")["mcpServers"]["specstream"]["url"],
                load("configs/cline/cline_mcp_settings.json")["mcpServers"]["specstream"]["url"]]
        codex = (ROOT / "configs/codex/config.toml").read_text(encoding="utf-8")
        urls.append(re.search(r'^url = "([^"]+)"', codex, re.M).group(1))
        self.assertIn('bearer_token_env_var = "SPECSTREAM_API_KEY"', codex)
        for url in urls:
            self.assertEqual(url, f"{HOSTED}?tools={default}")
        stdio_env = load("configs/stdio/.mcp.json")["mcpServers"]["specstream"]["env"]
        self.assertEqual(stdio_env["SPECSTREAM_MCP_TOOLS"], default)

    def test_stdio_fallback_pins_version(self):
        srv = load("configs/stdio/.mcp.json")["mcpServers"]["specstream"]
        self.assertEqual(srv["command"], "uvx")
        self.assertEqual(srv["args"], ["--from", "specstream-mcp-stdio>=1.2.11", "specstream-mcp-stdio"])
        self.assertEqual(srv["env"]["SPECSTREAM_API_KEY"], "${SPECSTREAM_API_KEY}")


class Skills(unittest.TestCase):
    def test_skill_frontmatter(self):
        for name in SKILLS:
            meta, body = frontmatter((ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8"))
            self.assertEqual(meta.get("name"), name)
            self.assertTrue(NAME_RE.match(name) and len(name) <= 64)
            self.assertTrue(40 <= len(meta.get("description", "")) <= 1024, name)
            self.assertIn("Use ", meta["description"], f"{name}: description must say when to use it")
            self.assertTrue(body.strip().startswith("# "), name)

    def test_no_extra_or_missing_skills(self):
        found = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertEqual(found, sorted(SKILLS))

    def test_skills_name_only_served_tools(self):
        served = tools_in(load(".mcp.json")["mcpServers"]["specstream"]["url"])
        for name in SKILLS:
            text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            named = set(re.findall(r"`((?:search|read|list|get|check)_[a-z_]+)`", text)) - REPLY_FIELDS
            self.assertTrue(named, f"{name} names no tool")
            self.assertLessEqual(named, served, f"{name} names a tool the plugin does not serve")

    def test_prices_match_the_price_list(self):
        text = "\n".join((ROOT / "skills" / n / "SKILL.md").read_text(encoding="utf-8") for n in SKILLS)
        for price in ("$1 per 1,000 searches", "$0.80 per 1,000 pages", "$0.50 per 1,000 calls of 1 to 10",
                      "$4 per 1,000 calls", "$0.05 a lookup"):
            self.assertIn(price, text)


class Hygiene(unittest.TestCase):
    def files(self):
        skip = {".git", "__pycache__"}
        return [p for p in ROOT.rglob("*") if p.is_file() and not skip & set(p.parts)]

    def test_no_key_leaks(self):
        for path in self.files():
            text = path.read_text(encoding="utf-8", errors="ignore")
            if path.name == "test_plugin.py":
                continue
            self.assertIsNone(KEY_RE.search(text), f"possible secret in {path.relative_to(ROOT)}")

    def test_every_json_parses(self):
        for path in self.files():
            if path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"))

    def test_no_dashes_in_prose(self):
        for path in [ROOT / "README.md"] + [ROOT / "skills" / n / "SKILL.md" for n in SKILLS]:
            for line in prose_lines(path.read_text(encoding="utf-8")):
                body = line.lstrip()
                if body.startswith("#"):
                    body = body.lstrip("#")
                for d in DASHES:
                    self.assertNotIn(d, body, f"{path.name}: {line!r}")


if __name__ == "__main__":
    result = unittest.main(verbosity=2, exit=False).result
    sys.exit(0 if result.wasSuccessful() else 1)
