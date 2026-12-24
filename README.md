<div align="center">

<img src="assets/icon.svg" alt="Raycast 简体中文汉化图标" width="84" height="84" />

# Raycast macOS 简体中文汉化补丁

**写给 Raycast for macOS（v2 架构）的非官方简体中文汉化补丁（Raycast Chinese / zh-CN Localization）**

不改任何 Mach-O 可执行文件，官方代码签名、账号云同步与系统权限原封不动；主搜索支持中英文双语匹配，双击即可一键安装或无损还原英文原版。

[![GitHub Release](https://img.shields.io/github/v/release/wanglipingep/raycast-mac-chinese?style=flat-square&color=FF6363&label=最新版本)](https://github.com/wanglipingep/raycast-mac-chinese/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/wanglipingep/raycast-mac-chinese/total?style=flat-square&color=1faf5a&label=总下载量)](https://github.com/wanglipingep/raycast-mac-chinese/releases)
[![Stars](https://img.shields.io/github/stars/wanglipingep/raycast-mac-chinese?style=flat-square&color=f59e0b&label=Stars)](https://github.com/wanglipingep/raycast-mac-chinese/stargazers)
![Raycast Version](https://img.shields.io/badge/适配_Raycast-v2.18.1.0-FF6363?style=flat-square)
![Platform](https://img.shields.io/badge/macOS-Apple_Silicon_%2F_Intel-0071e3?style=flat-square)
![Translations](https://img.shields.io/badge/简体中文词条-7245%2B-16a34a?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-64748b?style=flat-square)

[🌐 在线互动预览](https://wanglp.cn:8081/raycast-chinese/) · [📦 下载最新补丁](https://github.com/wanglipingep/raycast-mac-chinese/releases/latest) · [⚡ 一键安装](#-快速安装) · [❓ 常见问题](#-常见问题-faq) · [📝 更新日志](CHANGELOG.md)

</div>

---

## 效果预览

> 想先体验中英文双语搜索手感？访问 **[在线互动预览页](https://wanglp.cn:8081/raycast-chinese/)** 可直接试搜 `kill`、`剪贴板`、`trans`、`窗口` 等关键词并点击放大实机截图。

### 主搜索窗口（实机）
> 命令名称、分类标题、右侧类型标签与底部快捷提示全覆盖，同时完整保留原有英文缩写与别名习惯。

![Raycast 主搜索窗口简体中文汉化效果](assets/preview-main.png)

### 设置界面（实机）
> 侧栏分类、通用/外观/启动器/快捷指令/AI/高级设置、开关选项与说明文案完整汉化。

![Raycast 设置界面简体中文汉化效果](assets/preview-settings.png)

---

## 为什么选择这个汉化补丁？

| 特性维度 | 本汉化补丁（非侵入式） | 传统修改二进制 / 重签名方案 |
| :--- | :---: | :---: |
| **保留官方代码签名 & Hardened Runtime** | ✅ 完整保留，不碰 Mach-O | ❌ 破坏签名，需重新自签 |
| **Raycast Pro / 账号登录 / Cloud Sync** | ✅ 无感保留，不掉登录 | ❌ Keychain 凭证容易失效 |
| **macOS 辅助功能 / 录屏 / 自动化权限** | ✅ 原封不动，无需重授权 | ❌ TCC 权限大概率重置 |
| **主搜索中英文双语匹配** | ✅ 输中文或英文均可秒出 | ⚠️ 往往只能二选一 |
| **个人内容防误翻（笔记/AI 对话/代码）** | ✅ 自动隔离跳过用户数据 | ⚠️ 易误改内容 |
| **一键安装与无损还原原版** | ✅ 双击 `.command` 一键切换 | ❌ 需重装整个应用 |

### 四大核心亮点

1. **不改二进制，保留全部系统信任**
   仅作用于前端界面资源与后端索引词条，不触碰任何 Mach-O 可执行文件，官方代码签名、Hardened Runtime、账号云同步与辅助功能权限都不会失效。
2. **7,245 条词条 + 动态模板翻译**
   覆盖主搜索、小组件（Widgets）、Wrapped 年度总结、设置全部子页、AI 聊天与预设、Raycast 笔记、主题工坊、欢迎页与内置扩展，同时支持数量统计（如 `Results (12)` → `结果 (12)`）、相对时间（`5 minutes ago` → `5 分钟前`）、桌面/显示器编号与动态占位符的上下文模板翻译。
3. **中英文双语搜索，兼顾老用户习惯**
   在 `backend/index.mjs` 通过最小化构造器 Hook 翻译命令标题的同时，自动把原英文标题写入 `keywords`——原有英文缩写习惯完全保留，想直接搜中文也精准命中：

   | 你输入的关键词（英文） | 你输入的关键词（中文） | 命中结果示例 |
   | :--- | :--- | :--- |
   | `clip` / `clipboard` | `剪贴板` | 剪贴板历史（Clipboard History） |
   | `kill` | `结束进程` | 结束进程（Kill Process） |
   | `left half` / `window` | `左半屏` / `窗口` | 左半屏、居中、最大化等窗口管理命令 |
   | `calc` | `计算器` | 计算器、计算器历史 |
   | `trans` | `翻译` / `谷歌翻译` | 翻译、即时翻译并复制/粘贴 |
   | `empty trash` / `lock` | `废纸篓` / `锁屏` | 清倒废纸篓、锁定屏幕 |

4. **一键安装与无损还原**
   首次安装自动将原版文件备份到 `backups/<版本号>/`，随时双击 `一键还原英文.command` 或执行 `./uninstall.sh` 即可无损恢复官方英文原版。

---

## 覆盖范围

- **全部 10 个内置窗口**：主搜索窗口、设置窗口（通用 / 启动器 / 扩展 / AI / 模型 / 智能体 / 自动化 / 编程 / 云同步 / 组织 / 小组件 / 窗口管理 / 文件搜索 / 高级 / 关于）、AI 聊天窗口、Raycast 笔记窗口、主题工坊、Wrapped 年度总结窗口、欢迎引导、Pro 引导、反馈窗口。
- **40+ 内置扩展与 240+ 内置命令**：剪贴板历史、窗口管理、文件搜索、计算器、日历、联系人、表情与符号、词典、翻译、语音听写、文本片段、快速链接、截屏、Raycast 专注、脚本命令、系统操作、快捷指令、扩展商店、开发者工具、MCP 等。
- **常见第三方扩展补充**：已额外内置 **Google Chrome（谷歌浏览器）**、**Google Translate（谷歌翻译）**、**Kill Process（结束进程）** 及其全部子命令与设置项译文（持续扩充，欢迎提 Issue/PR）。

---

## 适用版本

| 汉化包版本 | 适配 Raycast 版本 | 说明 |
| :--- | :--- | :--- |
| **`v2.18.1.0`** | `Raycast 2.18.1.0` | **最新版**：新增 Raycast Wrapped 2026、Raycast Agents、AI 预设、MCP 导入、Fn 听写等 385 条译文，支持全部 10 个窗口 |
| `v2.16.2.0` | `Raycast 2.16.2.0` | 新增交互式小组件（Widgets）、浏览器配对别名、今日笔记、扩展分类更新与跨版本正则 Hook |
| `v2.15.1.0` | `Raycast 2.15.1.0` | 初始版本（前端运行时汉化 + 后端双语搜索 Hook） |

> 其他 Raycast 2.x 临近版本通常可直接兼容前端汉化；安装脚本内置 Node 语法校验，若新版本后端结构变化会自动安全降级为仅前端汉化模式，不会导致 Raycast 无法启动。

---

## ⚡ 快速安装

### 方式一：下载 Release 压缩包，双击一键安装（推荐新手）

1. **下载解压**：前往 [GitHub Releases 页面](https://github.com/wanglipingep/raycast-mac-chinese/releases/latest) 下载 `raycast-mac-chinese-v2.18.1.0.zip` 并解压。
2. **双击安装**：在访达（Finder）中打开解压后的文件夹，双击 **`一键安装汉化.command`**，脚本会自动完成备份原版、应用汉化、校验并重启 Raycast。
3. **无损还原 / 升级前准备**：如需恢复英文原版，或准备升级 Raycast 官方新版本前，双击 **`一键还原英文.command`** 即可恢复原版，升级后再重新双击安装。

> **macOS 首次运行提示**：如果从浏览器下载后双击提示「无法验证开发者」，请**右键点击** `一键安装汉化.command` 选择 **打开**，或在终端进入解压目录执行：
> ```bash
> xattr -cr . && ./install.sh
> ```

### 方式二：终端一行命令直接安装（推荐开发者）

```bash
curl -fsSL https://raw.githubusercontent.com/wanglipingep/raycast-mac-chinese/main/install.sh | bash
```

克隆仓库后也支持更多命令行参数：

```bash
# 一键安装 / 更新汉化并自动重启 Raycast
./install.sh

# 仅前端汉化（不修改 backend/index.mjs，不动搜索索引）
./install.sh --frontend-only

# 查看当前安装与汉化状态
./install.sh --status

# 应用补丁但不自动重启 Raycast
./install.sh --no-restart

# 一键卸载汉化、还原英文原版并重启 Raycast
./uninstall.sh
```

---

## ❓ 常见问题 (FAQ)

<details>
<summary><b>1. Raycast 官方支持中文吗？Raycast 怎么设置中文界面？</b></summary>

截至 Raycast 2.18.1.0，Raycast 官方仍未提供内置中文语言选项。本项目通过非侵入式前端运行时翻译 + 后端双语搜索索引 Hook，为 Raycast for macOS 提供接近全界面的简体中文体验。
</details>

<details>
<summary><b>2. 汉化后会影响 Apple Silicon (M1/M2/M3/M4) 性能、签名或账号同步吗？</b></summary>

不会。本补丁不修改任何 Mach-O 可执行文件，Apple Developer ID 代码签名、Hardened Runtime、Keychain 登录状态、Raycast Pro、Cloud Sync 以及 macOS 辅助功能/录屏权限均保持完整有效。运行时词典采用 O(1) Map 哈希查找并结合 WeakMap 缓存，性能开销几乎为零。
</details>

<details>
<summary><b>3. 汉化后我的笔记、AI 聊天记录、代码块或剪贴板内容会被误翻译吗？</b></summary>

不会。前端引擎内置严格的 DOM 隔离白名单，会自动跳过 `ProseMirror` 富文本编辑器、AI 聊天消息正文、代码块（`code` / `pre`）、终端（`xterm`）、文件列表项、文本片段预览，以及所有文件路径、邮箱和 URL。
</details>

<details>
<summary><b>4. 汉化后还能用英文搜索命令吗？</b></summary>

完全可以。后端补丁在将内置命令标题转为中文时，会自动将原英文标题写入该命令的 `keywords`，无论输入 `clipboard` 还是 `剪贴板`、输入 `left half` 还是 `左半屏` 都能精准命中。
</details>

<details>
<summary><b>5. Raycast 升级到新版本后汉化失效了怎么办？</b></summary>

Raycast 官方更新会覆盖应用包内的资源文件。建议在更新前先运行 `一键还原英文.command`（或 `./uninstall.sh`），更新完毕后再重新运行 `一键安装汉化.command`（或 `./install.sh`）。如果新版有新增英文文案或后端结构变动，欢迎提交 [新版本适配 Issue](https://github.com/wanglipingep/raycast-mac-chinese/issues/new/choose)。
</details>

<details>
<summary><b>6. 如何添加自定义翻译或汉化我安装的其他第三方扩展？</b></summary>

编辑 `translations/extensions_overrides.json` 或 `translations/core_overrides.json`，按 `"English": "中文"` 格式补充词条，然后重新运行 `./install.sh`（或双击 `一键安装汉化.command`）即可自动构建并立即生效。也欢迎提 PR 分享给更多人！
</details>

---

## 目录结构与二次开发

```text
raycast-mac-chinese/
├── VERSION                         # 当前适配版本号（2.18.1.0）
├── CHANGELOG.md                    # 更新日志
├── LICENSE                         # MIT 开源协议
├── 一键安装汉化.command             # 访达双击一键安装汉化并重启 Raycast
├── 一键还原英文.command             # 访达双击一键还原官方英文原版
├── install.sh                      # 命令行一键安装 / 更新 / 重启脚本
├── uninstall.sh                    # 命令行一键卸载并还原英文原版脚本
├── assets/                         # 图标与实机效果预览图
├── src/
│   └── zh-cn-i18n.js               # 前端零闪烁运行时汉化引擎
├── translations/
│   ├── chunk_00.json ~ 09.json     # Raycast 2.15.1.0 完整翻译词典
│   ├── extensions_overrides.json   # 第三方扩展译文补充
│   └── core_overrides.json         # 高频核心术语覆盖表
├── dist/                           # 预构建产物（zh-cn-dict.json / .js / i18n.js）
└── scripts/
    ├── raycast-zh.py               # 构建 / 应用 / 还原 / 状态检查 CLI
    ├── test_i18n.py                # 语法与运行时冒烟测试
    └── package_release.sh          # 打包 GitHub Release 压缩包脚本
```

修改词典后可执行 `./scripts/package_release.sh` 一键完成构建、冒烟测试并生成新的 Release 压缩包与 `SHA256SUMS.txt`。

---

## English Overview

**Raycast macOS Simplified Chinese (zh-CN) Localization Patch** for **Raycast v2.18.1.0** (v2 architecture):

- **Non-invasive & Code-Signature Safe**: Never modifies Mach-O binaries — preserves Apple Developer ID signature, Hardened Runtime, Keychain login, Raycast Pro / Cloud Sync, and macOS TCC permissions.
- **7,245+ Translations & Dynamic Templates**: Covers Root Search, Interactive Widgets, Wrapped 2026, Raycast Agents, AI Presets, MCP Import, all Settings views, AI Chat, Raycast Notes, Theme Studio, 40+ built-in extensions, 240+ commands, and popular third-party extensions.
- **Bilingual Search**: Search commands in either English (`clipboard`, `kill`, `left half`) or Chinese (`剪贴板`, `结束进程`, `左半屏`).
- **One-Click Install & Restore**: Download the latest release zip and double-click `一键安装汉化.command`, or run:
  ```bash
  curl -fsSL https://raw.githubusercontent.com/wanglipingep/raycast-mac-chinese/main/install.sh | bash
  ```

---

## 作者其他开源 macOS 效率工具

如果你喜欢这款小工具，也可以看看我在 [wanglp.cn](https://wanglp.cn:8081/) 开源维护的其他几款原生 macOS 效率应用（均免费开源、100% 本地离线）：

- **[NotepadPlus](https://github.com/wanglipingep/notepadPlus)** — 写给 Mac 的原生 Swift 文本与代码编辑器，支持多层级文档分组、JSON/SQL 词法工具、选中词自动高亮、日志 Tail 监控、文件比对与列编辑。
- **[WLP MenuBar](https://github.com/wanglipingep/WLP-MenuBar)** — 把 macOS 顶栏多余图标收进悬浮聚合条，解决刘海屏遮挡，悬停即现、原生左右键直达原应用菜单，静默待机 CPU 0.0%。
- **[更多在线本地开发工具与速查手册](https://wanglp.cn:8081/)** — JSON 格式化、时间戳转换、Cron 表达式、随机密码生成以及 Vim / Git / Linux 速查手册。

---

## 注意事项与免责声明

- 本项目为非官方开源社区汉化补丁，与 Raycast Technologies Inc. 无关联。
- 本仓库不包含任何 Raycast 官方程序文件，仅包含翻译词典与本地补丁脚本。
- 觉得好用的话，欢迎点一个 **Star ⭐** 支持一下，或者通过 [Issues](https://github.com/wanglipingep/raycast-mac-chinese/issues) 反馈漏翻与新版本需求！
