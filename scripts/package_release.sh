#!/usr/bin/env bash
set -euo pipefail

# 打包 GitHub Release 发布包（包含一键双击脚本、词典源码、构建产物与 SHA256 校验）

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="${1:-$(tr -d '[:space:]' < "$ROOT_DIR/VERSION")}"
PKG_NAME="raycast-mac-chinese-v${VERSION}"
RELEASES_DIR="$ROOT_DIR/releases"
STAGE_PARENT="$(mktemp -d)"
STAGE_DIR="$STAGE_PARENT/$PKG_NAME"

cleanup() {
  rm -rf "$STAGE_PARENT"
}
trap cleanup EXIT

echo "=== 正在打包 $PKG_NAME ==="

# 1. 重新构建最新词典并执行校验测试
python3 "$ROOT_DIR/scripts/raycast-zh.py" build
if command -v node >/dev/null 2>&1; then
  python3 "$ROOT_DIR/scripts/test_i18n.py"
fi

# 2. 拷贝发布文件（严格排除 backups/、extracted/、releases/、.git/ 等）
mkdir -p "$STAGE_DIR/scripts" "$STAGE_DIR/src" "$STAGE_DIR/dist" "$STAGE_DIR/translations"

cp "$ROOT_DIR/VERSION" "$STAGE_DIR/"
cp "$ROOT_DIR/LICENSE" "$STAGE_DIR/"
cp "$ROOT_DIR/README.md" "$STAGE_DIR/"
cp "$ROOT_DIR/CHANGELOG.md" "$STAGE_DIR/"
cp "$ROOT_DIR/install.sh" "$STAGE_DIR/"
cp "$ROOT_DIR/uninstall.sh" "$STAGE_DIR/"
cp "$ROOT_DIR/一键安装汉化.command" "$STAGE_DIR/"
cp "$ROOT_DIR/一键还原英文.command" "$STAGE_DIR/"

cp "$ROOT_DIR/scripts/raycast-zh.py" "$STAGE_DIR/scripts/"
cp "$ROOT_DIR/scripts/test_i18n.py" "$STAGE_DIR/scripts/"
cp "$ROOT_DIR/src/zh-cn-i18n.js" "$STAGE_DIR/src/"
cp "$ROOT_DIR/dist/zh-cn-dict.json" "$STAGE_DIR/dist/"
cp "$ROOT_DIR/dist/zh-cn-dict.js" "$STAGE_DIR/dist/"
cp "$ROOT_DIR/dist/zh-cn-i18n.js" "$STAGE_DIR/dist/"
cp "$ROOT_DIR/translations/"*.json "$STAGE_DIR/translations/"

# 确保可执行权限完整保留
chmod +x \
  "$STAGE_DIR/install.sh" \
  "$STAGE_DIR/uninstall.sh" \
  "$STAGE_DIR/一键安装汉化.command" \
  "$STAGE_DIR/一键还原英文.command" \
  "$STAGE_DIR/scripts/raycast-zh.py" \
  "$STAGE_DIR/scripts/test_i18n.py"

# 清除可能存在的 macOS 扩展属性（避免污染发布包）
xattr -cr "$STAGE_DIR" 2>/dev/null || true

# 3. 生成标准 UTF-8 zip 压缩包（保留 Unix 可执行权限，兼容 macOS 归档实用工具）与 SHA256 校验值
mkdir -p "$RELEASES_DIR"
ZIP_PATH="$RELEASES_DIR/${PKG_NAME}.zip"
rm -f "$ZIP_PATH"

python3 - "$STAGE_PARENT" "$PKG_NAME" "$ZIP_PATH" <<'PY'
import os, sys, time, zipfile
from pathlib import Path

stage_parent = Path(sys.argv[1])
pkg_name = sys.argv[2]
zip_path = Path(sys.argv[3])
pkg_root = stage_parent / pkg_name

with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for root, dirs, files in os.walk(pkg_root):
        dirs.sort()
        files.sort()
        for name in files:
            full = Path(root) / name
            rel = full.relative_to(stage_parent).as_posix()
            st = full.stat()
            zi = zipfile.ZipInfo(rel, date_time=time.localtime(st.st_mtime)[:6])
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.create_system = 3  # Unix
            zi.external_attr = (st.st_mode & 0xFFFF) << 16
            zi.flag_bits |= 0x800  # UTF-8 filename flag
            zf.writestr(zi, full.read_bytes())
PY

(cd "$RELEASES_DIR" && shasum -a 256 "${PKG_NAME}.zip" > "SHA256SUMS.txt")

echo ""
echo "✅ 打包完成："
ls -lh "$ZIP_PATH" "$RELEASES_DIR/SHA256SUMS.txt"
echo ""
echo "SHA256:"
cat "$RELEASES_DIR/SHA256SUMS.txt"
