#!/usr/bin/env bash
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

clear 2>/dev/null || true
echo "=============================================="
echo "     Raycast macOS 简体中文一键安装工具"
echo "=============================================="
echo ""

"$SCRIPT_DIR/install.sh"
EXIT_CODE=$?

echo ""
if [[ "$EXIT_CODE" -eq 0 ]]; then
  osascript -e 'display notification "Raycast 简体中文汉化已安装并重启完成" with title "Raycast 汉化完成"' >/dev/null 2>&1 || true
  echo "✅ 安装完成！现在可以直接呼出 Raycast 使用。"
else
  echo "❌ 安装过程中出现错误（退出码: $EXIT_CODE），请查看上方日志。"
fi

echo ""
read -r -p "按回车键关闭此窗口..." _
exit "$EXIT_CODE"
