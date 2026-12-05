# Raycast macOS 简体中文汉化补丁

![Version](https://img.shields.io/badge/Raycast-v2.15.1.0-FF6363?style=flat-square)
![Platform](https://img.shields.io/badge/macOS-Apple%20Silicon%20%2F%20Intel-blue?style=flat-square)
![Translations](https://img.shields.io/badge/词条数量-6712%2B-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)

针对 **Raycast for macOS 2.15.1.0**（v2 架构）的简体中文汉化工具与词典，支持访达双击一键安装与无损还原。

## 效果预览

### 主搜索窗口
![主搜索窗口汉化效果](assets/preview-main.png)

### 设置界面
![设置界面汉化效果](assets/preview-settings.png)

## 核心特性

- **不修改任何 Mach-O 可执行文件**：完整保留官方代码签名、Hardened Runtime、Keychain 登录状态、Cloud Sync 与 macOS 辅助功能/录屏/自动化权限，无需重新签名或重新登录。
- **全界面高覆盖翻译**：覆盖主搜索窗口、设置全部子页面、AI 聊天、Raycast 笔记、主题工坊、欢迎页、Pro 引导与反馈窗口，以及 40+ 内置扩展、240+ 内置命令与常见第三方扩展（Google Chrome、Google Translate、Kill Process）。
- **中英文双语搜索**：在 `backend/index.mjs` 中通过最小化函数入口 Hook 本地化内置命令与扩展标题，同时将原始英文标题自动写入 `keywords`，在主搜索中输中文（如“剪贴板”“左半屏”“废纸篓”）或输英文（如 `clipboard`、`left half`、`empty trash`）均可命中。
- **用户内容安全保护**：前端运行时引擎自动跳过笔记编辑器（ProseMirror）、AI 聊天回复/用户输入、代码块、终端、文件列表、文本片段预览以及文件路径与 URL，不会误翻个人内容。
- **一键备份与无损还原**：首次安装自动备份原始文件至 `backups/<版本号>/`，可随时一键恢复官方英文原版。

## 适用版本

| 汉化包版本 | 适配 Raycast 版本 | 说明 |
| :--- | :--- | :--- |
| `v2.15.1.0` | `2.15.1.0` | 完整适配（前端运行时汉化 + 后端双语搜索 Hook） |

## 快速安装

### 方式一：下载 Release 压缩包并双击安装（推荐）

1. 前往 [Releases 页面](https://github.com/wanglipingep/raycast-mac-chinese/releases/latest) 下载 `raycast-mac-chinese-v2.15.1.0.zip` 并解压。
2. 在访达（Finder）中打开解压后的文件夹：
   - 双击 **`一键安装汉化.command`**：自动备份原版、应用简体中文汉化并重启 Raycast。
   - 双击 **`一键还原英文.command`**：一键卸载汉化、恢复官方英文原版并重启 Raycast。

> **macOS 首次运行提示**：如果从浏览器下载压缩包后双击提示“无法验证开发者”，请**右键点击** `一键安装汉化.command` 选择 **打开**，或在终端进入解压目录执行：
> ```bash
> xattr -cr . && ./install.sh
> ```

### 方式二：终端一行命令直接安装

```bash
curl -fsSL https://raw.githubusercontent.com/wanglipingep/raycast-mac-chinese/main/install.sh | bash
```

本地仓库内也支持更多参数：

```bash
# 一键安装 / 更新汉化并自动重启 Raycast
./install.sh

# 仅前端汉化（不修改 backend/index.mjs）
./install.sh --frontend-only

# 查看当前汉化状态
./install.sh --status

# 一键卸载汉化、还原英文原版并重启 Raycast
./uninstall.sh
```

## 目录结构

```text
raycast-mac-chinese/
├── VERSION                     # 当前适配版本号（2.15.1.0）
├── CHANGELOG.md                # 更新日志
├── LICENSE                     # MIT 开源协议
├── 一键安装汉化.command         # 访达双击一键安装汉化并重启 Raycast
├── 一键还原英文.command         # 访达双击一键还原官方英文原版
├── install.sh                  # 命令行一键安装 / 更新 / 重启脚本
├── uninstall.sh                # 命令行一键卸载并还原英文原版脚本
├── src/
│   └── zh-cn-i18n.js           # 前端零闪烁运行时汉化引擎
├── translations/
│   ├── chunk_00.json ~ 09.json # Raycast 2.15.1.0 完整翻译词典
│   ├── extensions_overrides.json # 第三方扩展译文补充
│   └── core_overrides.json     # 高频核心术语覆盖表
├── dist/                       # 预构建产物（zh-cn-dict.json / zh-cn-dict.js / zh-cn-i18n.js）
└── scripts/
    ├── raycast-zh.py           # 构建 / 应用 / 还原 / 状态检查 CLI
    ├── test_i18n.py            # 语法与运行时冒烟测试
    └── package_release.sh      # 打包 GitHub Release 压缩包脚本
```

## 自定义词典与二次打包

如果你想补充更多第三方扩展译名或调整现有翻译：

1. 编辑 `translations/extensions_overrides.json` 或 `translations/core_overrides.json`。
2. 重新执行 `./install.sh`（或双击 `一键安装汉化.command`）即可自动重新构建词典并生效。
3. 执行 `./scripts/package_release.sh` 即可在 `releases/` 目录生成新的发布压缩包与 `SHA256SUMS.txt`。

## 注意事项与免责声明

- 本项目为非官方开源社区汉化补丁，与 Raycast Technologies Inc. 无关联。
- 升级 Raycast 官方版本前建议先双击 **`一键还原英文.command`**（或执行 `./uninstall.sh`）恢复原版，更新完成后再重新安装汉化。
- 本仓库不包含任何 Raycast 官方程序文件，仅包含翻译词典与本地补丁脚本。
