#!/usr/bin/env bash
set -euo pipefail

# Raycast macOS 简体中文一键安装 / 卸载脚本
# 支持本地运行 (./install.sh) 以及远程引导 (RAYCAST_ZH_REPO=<git-url> bash install.sh)

RAYCAST_APP="/Applications/Raycast.app"
BUNDLE_FRONTEND="$RAYCAST_APP/Contents/Resources/macos-app_RaycastDesktopApp.bundle/Contents/Resources/frontend"
TARGET_VERSION="2.15.1.0"
DEFAULT_REPO_URL="${RAYCAST_ZH_REPO:-https://github.com/wanglipingep/raycast-mac-chinese.git}"
DEFAULT_INSTALL_DIR="${RAYCAST_ZH_HOME:-$HOME/.raycast-mac-chinese}"

# 颜色输出
if [[ -t 1 ]]; then
  C_RESET='\033[0m'
  C_BOLD='\033[1m'
  C_GREEN='\033[0;32m'
  C_YELLOW='\033[0;33m'
  C_RED='\033[0;31m'
  C_CYAN='\033[0;36m'
else
  C_RESET='' C_BOLD='' C_GREEN='' C_YELLOW='' C_RED='' C_CYAN=''
fi

info()  { printf "${C_CYAN}[INFO]${C_RESET} %s\n" "$*"; }
ok()    { printf "${C_GREEN}[OK]${C_RESET}   %s\n" "$*"; }
warn()  { printf "${C_YELLOW}[WARN]${C_RESET} %s\n" "$*"; }
err()   { printf "${C_RED}[ERR]${C_RESET}  %s\n" "$*" >&2; }

usage() {
  cat <<'EOF'
Raycast macOS 简体中文一键安装脚本

用法:
  ./install.sh                  一键构建并应用汉化，自动重启 Raycast（默认）
  ./install.sh --frontend-only  仅汉化前端界面，不修改 backend/index.mjs
  ./install.sh --restore        一键卸载汉化、还原英文原版并重启 Raycast
  ./install.sh --status         查看当前安装与汉化状态
  ./install.sh --no-restart     应用/还原后不自动重启 Raycast
  ./install.sh -h, --help       显示本帮助信息
EOF
}

ACTION="install"
FRONTEND_ONLY=0
NO_RESTART=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --frontend-only|--no-backend)
      FRONTEND_ONLY=1
      shift
      ;;
    --restore|--uninstall)
      ACTION="restore"
      shift
      ;;
    --status)
      ACTION="status"
      shift
      ;;
    --no-restart)
      NO_RESTART=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      err "未知参数: $1"
      usage
      exit 1
      ;;
  esac
done

# 1. 环境检查
if [[ "$(uname -s)" != "Darwin" ]]; then
  err "本脚本仅支持 macOS。"
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  err "未找到 python3，请先安装 Xcode Command Line Tools 或 Python 3。"
  exit 1
fi

if [[ ! -d "$RAYCAST_APP" ]]; then
  err "未找到 $RAYCAST_APP，请先安装 Raycast。"
  exit 1
fi

if [[ ! -d "$BUNDLE_FRONTEND" ]]; then
  err "未找到 Raycast v2 前端资源目录：$BUNDLE_FRONTEND"
  err "请确认已安装 Raycast 2.x 版本。"
  exit 1
fi

# 2. 定位项目根目录（支持直接本地运行，也支持 curl | bash 配合 RAYCAST_ZH_REPO 克隆）
resolve_project_dir() {
  local script_path="${BASH_SOURCE[0]:-}"
  if [[ -n "$script_path" && -f "$script_path" ]]; then
    local dir
    dir="$(cd "$(dirname "$script_path")" && pwd)"
    if [[ -f "$dir/scripts/raycast-zh.py" ]]; then
      printf '%s\n' "$dir"
      return 0
    fi
  fi

  if [[ -f "$PWD/scripts/raycast-zh.py" ]]; then
    printf '%s\n' "$PWD"
    return 0
  fi

  if [[ -f "$DEFAULT_INSTALL_DIR/scripts/raycast-zh.py" ]]; then
    if command -v git >/dev/null 2>&1; then
      info "正在更新本地仓库: $DEFAULT_INSTALL_DIR"
      git -C "$DEFAULT_INSTALL_DIR" pull --ff-only >/dev/null 2>&1 || warn "仓库更新失败，继续使用本地版本。"
    fi
    printf '%s\n' "$DEFAULT_INSTALL_DIR"
    return 0
  fi

  if [[ -n "$DEFAULT_REPO_URL" ]]; then
    if ! command -v git >/dev/null 2>&1; then
      err "需要 git 才能拉取汉化仓库：$DEFAULT_REPO_URL"
      exit 1
    fi
    info "正在克隆汉化仓库到 $DEFAULT_INSTALL_DIR ..."
    git clone --depth 1 "$DEFAULT_REPO_URL" "$DEFAULT_INSTALL_DIR"
    printf '%s\n' "$DEFAULT_INSTALL_DIR"
    return 0
  fi

  err "未找到 scripts/raycast-zh.py。请在项目根目录运行 ./install.sh。"
  exit 1
}

PROJECT_DIR="$(resolve_project_dir)"
CLI="$PROJECT_DIR/scripts/raycast-zh.py"
if [[ -f "$PROJECT_DIR/VERSION" ]]; then
  TARGET_VERSION="$(tr -d '[:space:]' < "$PROJECT_DIR/VERSION")"
fi

INSTALLED_VERSION="$(defaults read "$RAYCAST_APP/Contents/Info.plist" CFBundleShortVersionString 2>/dev/null || echo "unknown")"

restart_raycast() {
  if [[ "$NO_RESTART" -eq 1 ]]; then
    info "已跳过重启（--no-restart）。请稍后手动重启 Raycast 使改动生效。"
    return 0
  fi

  info "正在重启 Raycast..."
  if pgrep -x Raycast >/dev/null 2>&1; then
    osascript -e 'tell application "Raycast" to quit' >/dev/null 2>&1 || true
    for _ in 1 2 3 4 5; do
      if ! pgrep -x Raycast >/dev/null 2>&1; then
        break
      fi
      sleep 0.5
    done
    if pgrep -x Raycast >/dev/null 2>&1; then
      killall Raycast >/dev/null 2>&1 || true
      sleep 1
    fi
  fi

  open -a "$RAYCAST_APP"

  # 等待主进程与后端启动完成
  local started=0
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    if pgrep -x Raycast >/dev/null 2>&1 && pgrep -f "Raycast Backend" >/dev/null 2>&1; then
      started=1
      break
    fi
    sleep 0.5
  done

  if [[ "$started" -eq 1 ]]; then
    ok "Raycast 已成功重启（主进程与后端均运行正常）。"
  else
    warn "已尝试启动 Raycast，但未在 5 秒内检测到后端进程，请手动打开 Raycast 检查。"
  fi
}

printf "${C_BOLD}=== Raycast macOS 简体中文汉化工具 ===${C_RESET}\n"
info "检测到本地 Raycast 版本: $INSTALLED_VERSION"

if [[ "$ACTION" == "status" ]]; then
  python3 "$CLI" status
  exit 0
fi

if [[ "$ACTION" == "restore" ]]; then
  info "正在还原 Raycast 为英文原版..."
  python3 "$CLI" restore
  restart_raycast
  ok "已还原为官方英文原版。"
  exit 0
fi

# 检查写入权限
if [[ ! -w "$BUNDLE_FRONTEND" ]]; then
  err "对 $BUNDLE_FRONTEND 没有写权限，请检查目录权限或使用 sudo 运行。"
  exit 1
fi

if [[ "$INSTALLED_VERSION" != "$TARGET_VERSION" ]]; then
  warn "当前 Raycast 版本为 $INSTALLED_VERSION，本补丁针对 $TARGET_VERSION 测试。"
  warn "前端运行时汉化通常仍可兼容；若后端 Hook 未命中将自动跳过并保留前端汉化。"
fi

# 3. 构建词典（若存在翻译源文件则自动构建最新词典）
if compgen -G "$PROJECT_DIR/translations/chunk_*.json" >/dev/null 2>&1; then
  info "正在构建简体中文词典..."
  python3 "$CLI" build
elif [[ ! -f "$PROJECT_DIR/dist/zh-cn-dict.js" || ! -f "$PROJECT_DIR/dist/zh-cn-i18n.js" ]]; then
  err "未找到 translations/ 源文件或预构建的 dist/ 产物。"
  exit 1
fi

# 4. 备份并应用补丁
info "正在备份原版文件并应用汉化..."
if [[ "$FRONTEND_ONLY" -eq 1 ]]; then
  python3 "$CLI" apply --no-backend
else
  python3 "$CLI" apply
fi

# 5. 若有 Raycast 自带 Node，顺便校验后端语法（启用后端补丁时）
RAYCAST_NODE="$(ls "$HOME/Library/Application Support/com.raycast.macos/node/runtime"/node-*/bin/node 2>/dev/null | head -n 1 || true)"
BACKEND_MJS="$RAYCAST_APP/Contents/Resources/macos-app_RaycastDesktopApp.bundle/Contents/Resources/backend/index.mjs"
if [[ "$FRONTEND_ONLY" -eq 0 && -n "$RAYCAST_NODE" && -x "$RAYCAST_NODE" && -f "$BACKEND_MJS" ]]; then
  if "$RAYCAST_NODE" --check "$BACKEND_MJS" >/dev/null 2>&1; then
    ok "后端脚本语法校验通过。"
  else
    err "后端脚本语法校验失败，正在自动回滚为仅前端汉化模式..."
    python3 "$CLI" apply --no-backend
  fi
fi

# 6. 重启 Raycast 并汇报状态
restart_raycast
echo ""
python3 "$CLI" status
echo ""
ok "Raycast 简体中文汉化完成！现在即可呼出 Raycast 使用。"
info "如需还原英文原版，随时运行: $PROJECT_DIR/uninstall.sh"
