
- 掌握 Python 基础语法与常用数据结构。
- 能独立编写小型脚本和完成基本项目（数据处理/简单 Web 服务）。
---
## 环境准备（0.5 小时）
- 安装 Python（Windows）：https://www.python.org/downloads/windows/，勾选“Add Python to PATH”。
- 验证：
```powershell
python --version
python -m pip --version
- 创建虚拟环境并激活：
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # PowerShell
```
- 推荐编辑器：VS Code（安装 Python 扩展）。

---

## 学习节奏说明
- 每天 45–90 分钟学习与练习。每周 5 天、休息 2 天。每周最后一天做一个小项目或复盘。

---

## 周计划总览
- 第 1 周：基础语法、数据结构、函数与模块。练习：小脚本、字符串与文件操作。
- 第 2 周：面向对象、异常处理、常用标准库（os、json、datetime）、包管理与虚拟环境。
- 第 3 周：第三方库（requests、pandas）、简单数据处理与可视化、单元测试（pytest）。
- 第 4 周：Web 基础（Flask 或 FastAPI）、部署入门（Docker）、整合小项目与复盘。

---

## 每周详细计划

### 第 1 周（语法与数据结构）
- Day 1：变量、基本类型（int/float/str/bool），交互式 REPL 练习。 
- Day 2：列表、元组、字典、集合及常用操作（增删改查）。
- Day 3：条件分支与循环（for/while），列表推导式。
- Day 4：函数（参数、返回、可变参数、lambda），模块与 import。
- Day 5：文件读写、字符串处理（split/join/format）。
- 周末练习：实现一个文本词频统计脚本（读取文本，输出 top10 单词）。
### 第 2 周（进阶与工程实践）
- Day 1：异常处理（try/except/finally），上下文管理器（with）。
- Day 2：面向对象基础（class、实例、继承、方法）。
- Day 3：包结构、`__init__.py`、安装本地包（`pip install -e .`）。
- Day 4：logging、配置文件（json/yaml）、argparse 命令行参数。
- Day 5：虚拟环境、pip/requirements.txt、简介 `poetry`。
- 周末练习：构建一个命令行工具（带参数、日志、配置）。

### 第 3 周（数据与测试）
- Day 1：使用 `requests` 发起 HTTP 请求，解析 JSON。
- Day 2：pandas 基础（Series/DataFrame、读写 CSV）。
- Day 4：可视化入门（matplotlib/seaborn）绘制图表。
- Day 5：单元测试与 pytest（断言、fixture、覆盖率）。
- 周末练习：从 API 获取数据，清洗并绘图，写测试覆盖核心函数。

### 第 4 周（Web 与部署）
- Day 1：Flask 或 FastAPI 入门，创建简单路由与 JSON 接口。
- Day 2：表单/请求参数处理与数据验证（pydantic）。
- Day 3：使用 Uvicorn/Gunicorn 本地运行与调试。
- Day 4：Dockerfile 基础，容器化示例应用。
- Day 5：将项目整理为可运行仓库并编写 README。
- 周末复盘：完成一个小项目（例如：数据采集+API服务+Docker）。

---

## 推荐练习题（按周）
- 词频统计、CSV 合并、简单爬虫（requests+BeautifulSoup）。
- 数据透视表（pandas）、绘制统计图表。 
- REST API：实现增删改查（CRUD）并写测试。

---

## 常用命令速查
```powershell
# 创建/激活 venv
python -m venv .venv
.venv\Scripts\Activate.ps1

# 安装包
pip install requests pandas flask pytest black

# 运行测试
pytest

# 将项目安装为可编辑包
pip install -e .
```

---

## 学习资源
- 官方文档：https://docs.python.org/3/tutorial/
- 中文教程：廖雪峰 Python 教程
- 练习平台：LeetCode、Codewars
- 深入教程：Real Python、官方库文档、YouTube 教程

---

## 建议与技巧
- 代码要多写、多读，多做小项目把知识串起来。
- 用 `git` 管理练习项目并每日提交；写 README 说明思路。
- 遇到问题先用 print/断点调试，再查文档。

---

*文件已生成于工作区，可根据你的背景（数据/后端/自动化）定制为 6-8 周或缩短为 2 周强化计划。*