#!/usr/bin/env python3
"""Syntax and smoke tests for Raycast zh-CN localization engine and dictionary."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SRC = ROOT / "src"


def main() -> int:
    # 1. Check JS syntax of src/zh-cn-i18n.js and dist/zh-cn-dict.js via node --check
    for js_file in [SRC / "zh-cn-i18n.js", DIST / "zh-cn-dict.js"]:
        if not js_file.exists():
            print(f"Missing {js_file}", file=sys.stderr)
            return 1
        res = subprocess.run(["node", "--check", str(js_file)], capture_output=True, text=True)
        if res.returncode != 0:
            print(f"Syntax error in {js_file}:\n{res.stderr}", file=sys.stderr)
            return 1
        print(f"Syntax OK: {js_file.name}")

    # 2. Validate dist/zh-cn-dict.json quality
    d = json.loads((DIST / "zh-cn-dict.json").read_text(encoding="utf-8"))
    assert len(d) > 5000, f"Expected >5000 entries, got {len(d)}"

    # Spot-check critical UI strings
    required = {
        "Settings": "设置",
        "Clipboard History": "剪贴板历史",
        "Window Management": "窗口管理",
        "Search for apps and commands…": "搜索应用和命令…",
        "General": "通用",
        "Extensions": "扩展",
        "Advanced": "高级",
        "Cancel": "取消",
        "Delete": "删除",
        "Left Half": "左半屏",
        "Empty Trash": "清倒废纸篓",
        "Quit Raycast": "退出 Raycast",
    }
    for en, expected_zh in required.items():
        actual = d.get(en)
        assert actual == expected_zh, f"Mismatch for {en!r}: got {actual!r}, expected {expected_zh!r}"
    print(f"Dictionary spot-checks passed ({len(d)} total entries).")

    # 3. Smoke-test zh-cn-i18n.js translation function inside Node VM
    smoke_js = r"""
    const fs = require('fs');
    const vm = require('vm');
    const dictCode = fs.readFileSync(process.argv[1], 'utf8');
    const i18nCode = fs.readFileSync(process.argv[2], 'utf8');

    const sandbox = {
      window: {},
      document: {
        readyState: 'complete',
        documentElement: null,
        getElementById: () => null,
        addEventListener: () => {},
      },
      Element: { prototype: { setAttribute: function() {} } },
      MutationObserver: class { observe() {} },
      NodeFilter: { SHOW_ELEMENT: 1, SHOW_TEXT: 4 },
      WeakMap, Map, Set, Object, Array, RegExp, String, Error,
    };
    sandbox.window = sandbox;
    vm.createContext(sandbox);
    vm.runInContext(dictCode, sandbox);
    vm.runInContext(i18nCode, sandbox);

    const api = sandbox.window.__RAYCAST_ZH_CN__;
    const cases = [
      ['Search for apps and commands...', '搜索应用和命令…'],
      ['  Settings  ', '  设置  '],
      ['Results (42)', '结果 (42)'],
      ['15 items', '15 项'],
      ['5 minutes ago', '5 分钟前'],
      ['Version 2.15.1.0', '版本 2.15.1.0'],
      ['Move to Desktop 3', '移至桌面 3'],
      ['Move to Desktop 12', '移至桌面 12'],
      ['Open in Finder', '在 Finder 中打开'],
      ['https://raycast.com', null],
      ['/Users/test/file.txt', null],
      ['已经是中文', null],
    ];
    for (const [inp, exp] of cases) {
      const got = api.translate(inp);
      if (got !== exp) {
        console.error('FAIL:', JSON.stringify(inp), '=>', JSON.stringify(got), 'expected', JSON.stringify(exp));
        process.exit(1);
      }
    }
    console.log('Runtime engine smoke tests passed (' + cases.length + '/' + cases.length + '), dictSize=' + api.dictSize);
    """
    res = subprocess.run(
        ["node", "-e", smoke_js, str(DIST / "zh-cn-dict.js"), str(SRC / "zh-cn-i18n.js")],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print(f"Runtime smoke test failed:\n{res.stdout}\n{res.stderr}", file=sys.stderr)
        return 1
    print(res.stdout.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
