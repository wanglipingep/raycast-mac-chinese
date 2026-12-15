#!/usr/bin/env python3
"""
Raycast macOS (2.15.1.0) Simplified Chinese Localization Tool.

Commands:
  build    Merge all translation chunks into dist/zh-cn-dict.json & dist/zh-cn-dict.js
  apply    Back up original Raycast resources and apply Chinese localization
  restore  Restore Raycast to pristine original English files
  status   Show installation and localization status
"""

import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
TRANSLATIONS_DIR = ROOT_DIR / "translations"
EXTRACTED_DIR = ROOT_DIR / "extracted"
DIST_DIR = ROOT_DIR / "dist"
BACKUPS_DIR = ROOT_DIR / "backups"

RAYCAST_APP = Path("/Applications/Raycast.app")
BUNDLE_RES = (
    RAYCAST_APP
    / "Contents/Resources/macos-app_RaycastDesktopApp.bundle/Contents/Resources"
)
FRONTEND_DIR = BUNDLE_RES / "frontend"
BACKEND_DIR = BUNDLE_RES / "backend"
BACKEND_ENTRY = BACKEND_DIR / "index.mjs"

HTML_MARKER_START = "<!-- RAYCAST-ZH-CN-START -->"
HTML_MARKER_END = "<!-- RAYCAST-ZH-CN-END -->"
HTML_SNIPPET = (
    f"{HTML_MARKER_START}"
    '<script src="./zh-cn-dict.js"></script>'
    '<script src="./zh-cn-i18n.js"></script>'
    f"{HTML_MARKER_END}"
)

BACKEND_MARKER = "/* RAYCAST-ZH-CN-BACKEND-PATCH */"

BACKEND_HEADER = (
    f"{BACKEND_MARKER}\n"
    'import { readFileSync as __zhReadFileSync } from "node:fs";\n'
    'import { fileURLToPath as __zhFileURLToPath } from "node:url";\n'
    'import { dirname as __zhDirname, join as __zhJoin } from "node:path";\n'
    "const __zhDict = (() => {\n"
    "  try {\n"
    "    const dir = __zhDirname(__zhFileURLToPath(import.meta.url));\n"
    '    const raw = JSON.parse(__zhReadFileSync(__zhJoin(dir, "../frontend/zh-cn-dict.json"), "utf8"));\n'
    "    const exact = new Map();\n"
    "    const norm = new Map();\n"
    '    const normKey = (s) => s.replace(/[\\u2018\\u2019]/g, "\'").replace(/[\\u201C\\u201D]/g, \'"\').replace(/\\.\\.\\./g, "\\u2026").replace(/\\s+/g, " ").trim();\n'
    "    for (const [k, v] of Object.entries(raw)) {\n"
    '      if (typeof v === "string" && v && v !== k) {\n'
    "        exact.set(k, v);\n"
    "        const nk = normKey(k);\n"
    "        if (!norm.has(nk)) norm.set(nk, v);\n"
    "      }\n"
    "    }\n"
    "    return { exact, norm, normKey };\n"
    "  } catch {\n"
    "    return { exact: new Map(), norm: new Map(), normKey: (s) => s };\n"
    "  }\n"
    "})();\n"
    "function __zhT(s) {\n"
    '  if (typeof s !== "string" || !s) return s;\n'
    "  const hit = __zhDict.exact.get(s) ?? __zhDict.norm.get(__zhDict.normKey(s));\n"
    "  return hit || s;\n"
    "}\n"
    "function __zhPatchObj(obj, preserveTitleInKeywords = false) {\n"
    '  if (!obj || typeof obj !== "object") return obj;\n'
    "  try {\n"
    "    const next = { ...obj };\n"
    '    if (typeof next.title === "string") {\n'
    "      const zh = __zhT(next.title);\n"
    "      if (zh !== next.title) {\n"
    "        if (preserveTitleInKeywords) {\n"
    "          const existing = Array.isArray(next.keywords) ? next.keywords : [];\n"
    "          if (!existing.includes(next.title)) {\n"
    "            next.keywords = [next.title, ...existing];\n"
    "          }\n"
    "        }\n"
    "        next.title = zh;\n"
    "      }\n"
    "    }\n"
    '    if (typeof next.subtitle === "string") next.subtitle = __zhT(next.subtitle);\n'
    '    if (typeof next.description === "string") next.description = __zhT(next.description);\n'
    '    if (typeof next.label === "string") next.label = __zhT(next.label);\n'
    '    if (typeof next.placeholder === "string") next.placeholder = __zhT(next.placeholder);\n'
    "    return next;\n"
    "  } catch {\n"
    "    return obj;\n"
    "  }\n"
    "}\n"
)


def get_raycast_version() -> str:
    plist = RAYCAST_APP / "Contents/Info.plist"
    if not plist.exists():
        return "not-installed"
    try:
        out = subprocess.check_output(
            ["defaults", "read", str(plist), "CFBundleShortVersionString"],
            text=True,
        ).strip()
        return out
    except Exception:
        return "unknown"


def cmd_build(_args) -> int:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    merged: dict[str, str] = {}

    # Merge base chunks + version delta files + overrides (in deterministic precedence order)
    source_files = (
        sorted(TRANSLATIONS_DIR.glob("chunk_*.json"))
        + sorted(TRANSLATIONS_DIR.glob("v*.json"))
    )
    if not source_files:
        print("Error: no translations/chunk_*.json files found.", file=sys.stderr)
        return 1

    for cf in source_files:
        data = json.loads(cf.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            print(f"Error: {cf} is not a JSON object.", file=sys.stderr)
            return 1
        for k, v in data.items():
            if isinstance(k, str) and isinstance(v, str) and v.strip() and v.strip() != k.strip():
                merged[k] = v

    for override_name in ("extensions_overrides.json", "core_overrides.json"):
        overrides_path = TRANSLATIONS_DIR / override_name
        if overrides_path.exists():
            overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
            for k, v in overrides.items():
                if isinstance(k, str) and isinstance(v, str) and v.strip():
                    merged[k] = v

    # Sort keys deterministically
    sorted_dict = dict(sorted(merged.items(), key=lambda kv: kv[0]))

    dict_json_path = DIST_DIR / "zh-cn-dict.json"
    dict_js_path = DIST_DIR / "zh-cn-dict.js"
    i18n_js_dst = DIST_DIR / "zh-cn-i18n.js"

    dict_json_path.write_text(
        json.dumps(sorted_dict, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    dict_js_path.write_text(
        "window.__RAYCAST_ZH_CN_DICT__="
        + json.dumps(sorted_dict, ensure_ascii=False, separators=(",", ":"))
        + ";\n",
        encoding="utf-8",
    )
    shutil.copy2(SRC_DIR / "zh-cn-i18n.js", i18n_js_dst)

    # Compute coverage against extracted master UI strings if available
    master_path = EXTRACTED_DIR / "master_ui_strings.json"
    cov_msg = ""
    if master_path.exists():
        master = json.loads(master_path.read_text(encoding="utf-8"))
        hits = sum(1 for s in master if s in sorted_dict)
        cov_msg = f" (coverage vs extracted master: {hits}/{len(master)} = {hits*100/len(master):.1f}%)"

    print(f"Built {len(sorted_dict)} Simplified Chinese translations{cov_msg}")
    print(f"  -> {dict_json_path} ({dict_json_path.stat().st_size / 1024:.1f} KB)")
    print(f"  -> {dict_js_path} ({dict_js_path.stat().st_size / 1024:.1f} KB)")
    print(f"  -> {i18n_js_dst} ({i18n_js_dst.stat().st_size / 1024:.1f} KB)")
    return 0


def patch_backend_js(original_code: str) -> tuple[str, int]:
    """Safely hook static command, extension, action, and menu-bar builders in backend/index.mjs.

    Uses structural regex matching so minified identifier renames across Raycast 2.x builds
    continue to match cleanly.
    """
    if BACKEND_MARKER in original_code:
        return original_code, 0

    regex_hooks = [
        # 1. Static command builder: function z(e){return{actions(t){return{kind:`static`,...e,actions:t}}}}
        (
            "static_cmd_builder",
            re.compile(
                r"(function [A-Za-z0-9_$]+\(e\)\{)(return\{actions\(t\)\{return\{kind:`static`,\.\.\.e,actions:t\}\}\}\})"
            ),
            r"\1e=__zhPatchObj(e,!0);\2",
        ),
        # 2. Built-in extension builder: function Dm(e){let t=e.key,n=Mvt(t),r={},i={};for(let n of Object.keys(e.commands))
        (
            "ext_builder",
            re.compile(
                r"(function [A-Za-z0-9_$]+\(e\)\{)(let t=e\.key,[A-Za-z0-9_$]+=[A-Za-z0-9_$]+\(t\),r=\{\},i=\{\};for\(let [A-Za-z0-9_$]+ of Object\.keys\(e\.commands\)\))"
            ),
            r"\1e=__zhPatchObj(e,!1);\2",
        ),
        # 3 & 4. Action clone + Open Command action builder
        (
            "action_builders",
            re.compile(
                r"(function [A-Za-z0-9_$]+\(e\)\{)return\{\.\.\.e\}(\}function [A-Za-z0-9_$]+\(e\)\{return\s*)(\{name:[A-Za-z0-9_$]+,title:`Open Command`,icon:`app-window-list`,shortcut:[A-Za-z0-9_$]+\.primary,\.\.\.e\})(\})"
            ),
            r"\1return{...__zhPatchObj(e,!1)}\2 __zhPatchObj(\3,!1)\4",
        ),
        # 5. Menu Bar Extra tray builder
        (
            "tray_builder",
            re.compile(
                r"(function [A-Za-z0-9_$]+\(e\)\{return\{actions:\{sections:\[\{id:`feature`,items:e\.map\(\(\{id:e,title:t,icon:n,style:r,shortcut:i\}\)=>\(\{id:e,title:)t(,)"
            ),
            r"\1__zhT(t)\2",
        ),
    ]

    code = original_code
    applied = 0
    for name, pattern, replacement in regex_hooks:
        matches = list(pattern.finditer(code))
        if len(matches) == 1:
            code = pattern.sub(replacement, code, count=1)
            applied += 2 if name == "action_builders" else 1
        else:
            print(f"Warning: backend hook {name} matched {len(matches)} times (expected 1).")

    if applied > 0:
        code = BACKEND_HEADER + code
    return code, applied


def cmd_apply(args) -> int:
    ver = get_raycast_version()
    if ver == "not-installed":
        print(f"Error: {RAYCAST_APP} not found.", file=sys.stderr)
        return 1
    if not FRONTEND_DIR.exists():
        print(f"Error: Frontend bundle directory not found: {FRONTEND_DIR}", file=sys.stderr)
        return 1

    # Ensure dist is built
    if not (DIST_DIR / "zh-cn-dict.js").exists() or not (DIST_DIR / "zh-cn-i18n.js").exists():
        rc = cmd_build(args)
        if rc != 0:
            return rc

    backup_dir = BACKUPS_DIR / ver
    backup_html_dir = backup_dir / "frontend"
    backup_be_dir = backup_dir / "backend"
    backup_html_dir.mkdir(parents=True, exist_ok=True)
    backup_be_dir.mkdir(parents=True, exist_ok=True)

    # 1. Copy dictionary + runtime script into Raycast frontend
    shutil.copy2(DIST_DIR / "zh-cn-dict.json", FRONTEND_DIR / "zh-cn-dict.json")
    shutil.copy2(DIST_DIR / "zh-cn-dict.js", FRONTEND_DIR / "zh-cn-dict.js")
    shutil.copy2(DIST_DIR / "zh-cn-i18n.js", FRONTEND_DIR / "zh-cn-i18n.js")

    # 2. Back up and patch all HTML entrypoints
    html_files = sorted(FRONTEND_DIR.glob("*.html"))
    patched_html = 0
    for hf in html_files:
        bk = backup_html_dir / hf.name
        orig = hf.read_text(encoding="utf-8")
        if not bk.exists():
            # Save pristine original (strip marker if somehow already present)
            clean_orig = re.sub(
                re.escape(HTML_MARKER_START) + r".*?" + re.escape(HTML_MARKER_END),
                "",
                orig,
                flags=re.S,
            )
            bk.write_text(clean_orig, encoding="utf-8")
        else:
            orig = bk.read_text(encoding="utf-8")

        if HTML_MARKER_START in orig:
            updated = re.sub(
                re.escape(HTML_MARKER_START) + r".*?" + re.escape(HTML_MARKER_END),
                HTML_SNIPPET,
                orig,
                flags=re.S,
            )
        else:
            # Insert right after <head> (or before first <script>) so it runs before app modules
            if "<script" in orig:
                updated = orig.replace("<script", f"{HTML_SNIPPET}\n    <script", 1)
            elif "</head>" in orig:
                updated = orig.replace("</head>", f"    {HTML_SNIPPET}\n  </head>", 1)
            else:
                updated = HTML_SNIPPET + "\n" + orig

        hf.write_text(updated, encoding="utf-8")
        patched_html += 1

    print(f"Frontend patched: {patched_html} HTML windows in Raycast {ver}")

    # 3. Optionally patch backend/index.mjs for bilingual search + native menu bar items
    if args.with_backend and BACKEND_ENTRY.exists():
        bk_be = backup_be_dir / "index.mjs"
        if not bk_be.exists():
            shutil.copy2(BACKEND_ENTRY, bk_be)
            orig_be = BACKEND_ENTRY.read_text(encoding="utf-8")
        else:
            orig_be = bk_be.read_text(encoding="utf-8")

        patched_be, hook_count = patch_backend_js(orig_be)
        if hook_count > 0:
            BACKEND_ENTRY.write_text(patched_be, encoding="utf-8")
            print(f"Backend patched: {hook_count}/5 constructor hooks applied in backend/index.mjs")
        else:
            print("Warning: backend/index.mjs was not patched (0 hooks matched).")
    elif not args.with_backend:
        # If previously patched backend, restore original backend
        bk_be = backup_be_dir / "index.mjs"
        if bk_be.exists() and BACKEND_MARKER in BACKEND_ENTRY.read_text(encoding="utf-8", errors="ignore"):
            shutil.copy2(bk_be, BACKEND_ENTRY)
            print("Restored original backend/index.mjs (frontend-only mode).")

    print(f"Backup stored safely at: {backup_dir}")
    return 0


def cmd_restore(_args) -> int:
    ver = get_raycast_version()
    backup_dir = BACKUPS_DIR / ver
    if not backup_dir.exists():
        # Try any available backup
        candidates = sorted(BACKUPS_DIR.glob("*"))
        if not candidates:
            print("Error: no backup directory found.", file=sys.stderr)
            return 1
        backup_dir = candidates[-1]

    restored_html = 0
    for bk in sorted((backup_dir / "frontend").glob("*.html")):
        shutil.copy2(bk, FRONTEND_DIR / bk.name)
        restored_html += 1

    for fname in ("zh-cn-dict.json", "zh-cn-dict.js", "zh-cn-i18n.js"):
        p = FRONTEND_DIR / fname
        if p.exists():
            p.unlink()

    bk_be = backup_dir / "backend/index.mjs"
    restored_be = False
    if bk_be.exists() and BACKEND_ENTRY.exists():
        shutil.copy2(bk_be, BACKEND_ENTRY)
        restored_be = True

    print(f"Restored Raycast {ver} from {backup_dir}:")
    print(f"  - HTML files restored: {restored_html}")
    print(f"  - Backend restored: {'yes' if restored_be else 'no (unchanged)'}")
    print("  - Injected zh-cn scripts removed")
    return 0


def cmd_status(_args) -> int:
    ver = get_raycast_version()
    print(f"Raycast version: {ver}")
    if not FRONTEND_DIR.exists():
        print("Status: Raycast bundle not found")
        return 1

    html_files = sorted(FRONTEND_DIR.glob("*.html"))
    injected = sum(1 for h in html_files if HTML_MARKER_START in h.read_text(encoding="utf-8", errors="ignore"))
    has_i18n = (FRONTEND_DIR / "zh-cn-i18n.js").exists()
    has_dict = (FRONTEND_DIR / "zh-cn-dict.js").exists()
    be_patched = BACKEND_ENTRY.exists() and BACKEND_MARKER in BACKEND_ENTRY.read_text(encoding="utf-8", errors="ignore")[:2048]
    backup_dir = BACKUPS_DIR / ver

    print(f"Frontend HTML patched: {injected}/{len(html_files)}")
    print(f"Runtime scripts installed: i18n={has_i18n}, dict={has_dict}")
    print(f"Backend bilingual search patch: {'enabled' if be_patched else 'disabled'}")
    print(f"Backup available ({ver}): {backup_dir.exists()}")
    if (FRONTEND_DIR / "zh-cn-dict.json").exists():
        d = json.loads((FRONTEND_DIR / "zh-cn-dict.json").read_text(encoding="utf-8"))
        print(f"Active dictionary entries: {len(d)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Raycast macOS Simplified Chinese localization manager")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("build", help="Merge translation chunks into dist/")
    p_apply = sub.add_parser("apply", help="Back up and apply Chinese localization to /Applications/Raycast.app")
    p_apply.add_argument(
        "--no-backend",
        dest="with_backend",
        action="store_false",
        default=True,
        help="Only patch frontend HTML/JS, leave backend/index.mjs untouched",
    )
    sub.add_parser("restore", help="Restore original English Raycast files from backup")
    sub.add_parser("status", help="Show current localization status")

    args = parser.parse_args()
    return {
        "build": cmd_build,
        "apply": cmd_apply,
        "restore": cmd_restore,
        "status": cmd_status,
    }[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
