# VS Code 使用说明

## 简介
Visual Studio Code（简称 VS Code）是一款轻量、可扩展的代码编辑器，支持多种语言、调试、版本控制和丰富的插件生态。本说明面向 Windows 用户，覆盖常用操作、快捷键和配置要点，帮助快速上手与日常开发。

---

## 目录
- 安装与启动
- 工作区与文件管理
- 常用快捷键（Windows）
- 界面与面板说明
- 编辑技巧
- 调试（Debug）
- Git 与版本控制
- 扩展与插件
- 设置（Settings）
- 集成终端
- 常见问题排查
- 参考资源

---

## 安装与启动
- 官方下载：访问 https://code.visualstudio.com/ 下载并按向导安装。
- 启动：在开始菜单或桌面双击 `Visual Studio Code`。
- 从当前目录打开：在资源管理器地址栏输入 `code .`（需在安装时勾选“Add to PATH”）。

---

## 工作区与文件管理
- 打开文件夹：`文件 -> 打开文件夹...` 或 `Ctrl+K Ctrl+O`。
- 工作区（Workspace）：可以保存为 `.code-workspace`，用来保存多文件夹和工作区范围设置。
- 快速打开文件：`Ctrl+P`，输入文件名（支持模糊匹配）。

---

## 常用快捷键（Windows）
- 命令面板：`Ctrl+Shift+P` 或 `F1`。
- 快速打开文件：`Ctrl+P`。
- 新建文件：`Ctrl+N`。
- 保存：`Ctrl+S`；全部保存：`Ctrl+K S`。
- 关闭编辑器：`Ctrl+W`。
- 切换侧边栏可见：`Ctrl+B`。
- 集成终端：`Ctrl+` `（Ctrl+反引号）`。
- 全局查找：`Ctrl+Shift+F`。
- 跳转到定义：`F12`；查找所有引用：`Shift+F12`。
- 多光标：`Alt+Click` 或 `Ctrl+Alt+Down/Up`。
- 格式化文档：`Shift+Alt+F`。
- 显示键盘快捷参考：`Ctrl+K Ctrl+S`。

---

## 界面与面板说明
- 活动栏（左侧）：资源管理器、搜索、源代码管理、运行与调试、扩展等图标入口。
- 侧边栏：显示当前活动项内容（如文件列表或扩展详情）。
- 编辑器区：代码编辑区，支持分屏（右键选项或 `Ctrl+\`）。
- 状态栏（底部）：显示当前分支、选中语言模式、错误/警告数量等。
- 命令面板：`Ctrl+Shift+P` 调用所有命令。

---

## 编辑技巧
- 多光标编辑：按住 `Alt` 并点击多个位置，或选中列后用 `Shift+Alt` 操作。
- 快速注释：行注释 `Ctrl+/`，块注释 `Shift+Alt+A`。
- 折叠/展开代码：`Ctrl+Shift+[ / ]`。
- 跳转到行：`Ctrl+G`。
- 选择匹配项：选中一处后 `Ctrl+D` 逐个选择相同内容，`Ctrl+Shift+L` 全部选择。

---

## 调试（Debug）
- 启动调试：`F5`。
- 添加断点：点击行号或按 `F9`。
- 调试面板：查看变量、调用堆栈、监视表达式和控制台输出。
- 配置调试：在 `.vscode/launch.json` 中添加对应运行配置（例如 Node.js、Python）。

---

## Git 与版本控制
- 内置 Git：在活动栏点击“源代码管理”或 `Ctrl+Shift+G`。
- 常用操作：提交、拉取、推送、分支切换、合并冲突查看等。
- 提交信息：在“更改”列表中输入提交信息并点击提交。
- 查看历史与差异：右键文件选择 `切换到...` 或使用扩展（GitLens）增强体验。

---

## 扩展与插件
- 安装扩展：活动栏选择扩展或 `Ctrl+Shift+X`，搜索并安装常用扩展如 `ESLint`、`Prettier`、`Python`、`C/C++`、`GitLens`、`Live Server` 等。
- 管理已安装扩展：可以禁用、卸载或为特定工作区启用。

---

## 设置（Settings）
- 打开设置：`Ctrl+,` 或 `文件 -> 首选项 -> 设置`。
- 用户设置 vs 工作区设置：用户设置对所有工作生效，工作区设置存储于 `.vscode/settings.json` 覆盖用户设置。
- 常用配置示例：
  - 自动保存：`"files.autoSave": "afterDelay"`
  - 默认格式化工具：`"editor.defaultFormatter": "esbenp.prettier-vscode"`
  - 代码折行：`"editor.wordWrap": "on"`

---

## 集成终端
- 打开终端：`Ctrl+` `（Ctrl+反引号）`。
- 新建终端：面板右上角 `+` 按钮或下拉选择终端类型（PowerShell、Cmd、WSL 等）。
- 切换终端：使用下拉菜单或面板快捷键。

---

## 常见问题排查
- 编辑器卡顿：尝试禁用高消耗扩展、更新 VS Code、增大内存或简化工作区。
- 插件失效：重启 VS Code 或重新安装扩展。
- 终端无法启动：确认默认 Shell 设置并检查系统环境变量。
- Git 操作异常：检查 `git` 是否在 PATH，或在终端运行 `git status` 查错。

---

## 参考资源
- 官方网站：https://code.visualstudio.com/
- 文档与快捷键参考（Windows）：`https://code.visualstudio.com/shortcuts/keyboard-shortcuts-windows.pdf`
- 常用扩展推荐：在扩展市场搜索对应语言或工具名（如 `Prettier`, `ESLint`, `GitLens`）。

---

## 后续建议
- 根据团队技术栈定制 `settings.json` 与推荐扩展。
- 如需公司风格指南或快捷键表，我可帮你生成并嵌入到该文档中。

---

*文档生成于工作区由助手自动创建，若需英文版或按照公司模板定制，请回复说明。*
