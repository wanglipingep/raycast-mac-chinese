# 更新日志 (Changelog)

## [v2.15.1.0] - 2026-12-05

### 新增
- 完整适配 **Raycast for macOS 2.15.1.0**（v2 架构）。
- 共收录 **6,712 条**简体中文词条，覆盖主搜索窗口、设置全部子页面、AI 聊天、Raycast 笔记、主题工坊、欢迎页、Pro 引导、反馈窗口，以及 40+ 内置扩展、240+ 内置命令与常见第三方扩展（Google Chrome、Google Translate、Kill Process）。
- 内置动态模板翻译引擎（数量统计、相对时间、版本号、桌面/显示器编号、动态搜索占位符等）。
- 后端 `backend/index.mjs` 最小化函数入口 Hook：内置命令与扩展支持**中英文双语搜索**（输入中文或原英文均可命中）。
- 零侵入签名保护：不改动任何 Mach-O 可执行文件，完整保留官方代码签名、Keychain 登录状态、Cloud Sync 与 macOS 系统权限。
- 提供访达双击即可运行的 `一键安装汉化.command` / `一键还原英文.command` 以及命令行工具 `install.sh` / `uninstall.sh`。
- 提供打包发布脚本 `scripts/package_release.sh`，一键生成 GitHub Release 压缩包与 SHA256 校验文件。
