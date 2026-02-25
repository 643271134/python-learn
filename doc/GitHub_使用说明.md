python --version
pip --version
py -3 --version
where pythonpython --version
pip --version
py -3 --version
where pythonpython --version
pip --version
py -3 --version
where python# GitHub 使用说明

## 简介
GitHub 是面向开发者的代码托管与协作平台，基于 Git 版本控制系统。此文档面向初学者与日常团队开发，覆盖账号、仓库管理、常用 Git 命令、分支与 Pull Request、Issue、CI/CD（GitHub Actions）、权限与安全、以及常用工作流示例。

---

## 目录
- 账号与安全
- 仓库（Repository）基础
- Git 基本命令
- 分支与工作流
- Pull Request 与代码审查
- Issue 与项目管理
- GitHub Actions（CI/CD）简介
- 远程协作实用技巧
- 常见问题与排查
- 参考资料

---

## 账号与安全
- 注册：访问 https://github.com 注册账号。建议使用公司邮箱。
- 个人访问令牌（PAT）：用于命令行或 CI 的身份验证，生成路径：Settings -> Developer settings -> Personal access tokens。
- SSH Key：推荐使用 SSH Key 登录与推送。生成并添加到 GitHub：

```bash
ssh-keygen -t ed25519 -C "you@example.com"
cat ~/.ssh/id_ed25519.pub  # 将内容复制到 GitHub > Settings > SSH and GPG keys
```

- 两步验证（2FA）：建议启用以增强账号安全。

---

## 仓库（Repository）基础
- 创建仓库：点击右上角 `New`，填写名称、描述、是否公开/私有、README 与 .gitignore 模板。
- 克隆仓库：

```bash
git clone git@github.com:ORG/REPO.git
# 或使用 https
git clone https://github.com/ORG/REPO.git
```

- 常见文件：`README.md`、`LICENSE`、`CONTRIBUTING.md`、`.github/`（Issue/PR 模板、工作流）。

---

## Git 基本命令（常用）
- 查看状态：`git status`
- 新建分支：`git checkout -b feat/xxx`
- 切换分支：`git checkout main`
- 添加变更：`git add .` 或 `git add <file>`
- 提交：`git commit -m "描述信息"`
- 拉取远端变更：`git pull`（建议使用 `git pull --rebase`）
- 推送：`git push origin <branch>`
- 合并分支（本地）：`git merge <branch>`
- 查看历史：`git log --oneline --graph --decorate`

---

## 分支与工作流
常见工作流：
- Git Flow：适用于发布周期较长的项目（`develop`/`release`/`hotfix` 等）。
- GitHub Flow：轻量，任何新功能在 feature 分支上开发，完成后发起 PR 到 `main` 并合并部署。
- Trunk-Based Development：短生命周期分支，频繁合并到主干。

分支命名建议：
- feat/xxx：新功能
- fix/xxx：修复bug
- chore/xxx：日常维护
- docs/xxx：文档

---

## Pull Request（PR）与代码审查
- 创建 PR：推送分支到远端后，在 GitHub 页面点击 `Compare & pull request`。
- PR 模板：在 `.github/PULL_REQUEST_TEMPLATE.md` 中定义标准内容（包括关联 Issue、变更描述、测试说明）。
- 审查流程：请求评审者、修复建议、通过 CI 后合并。可使用 `squash and merge` 或 `merge commit`。
- 合并前检查项：CI 绿色、代码审查通过、无冲突、更新 Changelog（如需）。

---

## Issue 与项目管理
- 新建 Issue：用于记录 Bug、需求或任务。使用标签（Labels）、指派人（Assignees）、里程碑（Milestones）。
- 模板 Issue：`.github/ISSUE_TEMPLATE/` 中可放置不同 Issue 模板（Bug/Feature/Question）。
- Projects / Discussions：用于更高阶的计划与社区讨论。

---

## GitHub Actions（CI/CD）简介
- 工作流文件路径：`.github/workflows/*.yml`。
- 常见触发器：`push`、`pull_request`、`schedule`、`workflow_dispatch`。
- 示例：Node.js 项目测试与发布基本工作流

```yaml
name: CI
on: [push, pull_request]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 18
      - run: npm ci
      - run: npm test
```

- 秘密管理：在仓库 Settings -> Secrets 添加 `ACTIONS_SECRET`，在工作流中通过 `secrets.NAME` 使用。




---

## 远程协作实用技巧
- Fork + PR：对外部仓库贡献时，先 Fork、在 Fork 上开分支、完成 PR。
- Rebase vs Merge：保持历史整洁可使用 `rebase`，但在公共分支上谨慎使用。
- Submodules / Subtrees：管理子仓库时使用。
- 大文件处理：使用 Git LFS 管理大文件（如二进制、模型文件）。

---

## 常见问题与排查
- 无法推送：检查远端地址与权限，确认是否使用 SSH key 或正确的 PAT。
- 合并冲突：手动解决冲突文件后 `git add` 并 `git commit`，然后 `git push`。
- 本地分支落后很多：可先 `git fetch`，再 `git rebase origin/main` 或 `git merge`。
- 忽略文件无效：编辑 `.gitignore` 后对已跟踪文件需先 `git rm --cached <file>`。

---

## 参考资料
- 官方文档：https://docs.github.com/
- Git 教程：https://git-scm.com/docs
- GitHub Actions：https://docs.github.com/actions

---

## 后续定制建议
- 我可以：
  - 根据你的仓库自动生成 `CONTRIBUTING.md`、Issue/PR 模板。
  - 生成示例 CI 工作流（Python/Node/C++ 等）。
  - 帮你把文档翻译成英文或提交为仓库文件并创建初始 PR。

---

*文档已自动创建到工作区，如需我把它提交到远端仓库或生成英文版，请告诉我仓库地址或偏好工作流。*
