#!/usr/bin/env bash
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

clear 2>/dev/null || true
echo "=============================================="
echo "     Raycast macOS 一键还原英文原版工具"
echo "=============================================="
echo ""

"$SCRIPT_DIR/uninstall.sh"
EXIT_CODE=$?

echo ""
if [[ "$EXIT_CODE" -eq 0 ]]; then
  osascript -e 'display notification "Raycast 已还原为官方英文原版并重启" with title "Raycast 还原完成"' >/dev/null 2>&1 || true
  echo "✅ 已成功还原为官方英文原版！"
else
  echo "❌ 还原过程中出现错误（退出码: $EXIT_CODE），请查看上方日志。"
fi

echo ""
read -r -p "按回车键关闭此窗口..." _
exit "$EXIT_CODE"
