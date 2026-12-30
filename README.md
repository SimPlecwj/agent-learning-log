# AI Agent 学习日志

- 建档日期：2026-12-25
- 正式学习周期：2026-12-28 ～ 2027-06-27
- 目标：完成 26 周学习计划，交付 2 个可评测、可部署的 AI Agent 应用
- 当前阶段：W1 · Python 与后端底座
# 命令行待办工具

一个用于练习 Python 基础与工程流程的命令行待办工具。任务支持添加、查看、完成和删除，并保存到本地 JSON 文件，程序退出后数据不会丢失。

## 功能

- `add`：添加一条待办，空内容会被拒绝
- `list`：查看全部待办，显示完成状态
- `done`：按序号把待办标记为已完成
- `delete`：按序号删除待办
- `quit`：退出程序
- 自动保存到 `task.json`，下次启动时自动读取

## 环境要求

- Python 3.12+
- uv

## 运行

在项目根目录执行：

```powershell
uv sync
uv run main.py
```

## 测试

```powershell
uv run pytest -q
```

测试覆盖：

- 保存后再读取的数据一致
- 任务文件不存在时返回空列表
- 保存的中文 JSON 可读，没有被转义
- 再次保存会覆盖旧内容
- 空列表可以正常保存和读取

## 数据存储

数据保存在项目根目录的 `task.json` 中，由程序自动创建和更新。该文件只保存本地运行数据，已加入 `.gitignore`，不会提交到 Git。

## 使用示例

```text
命令（add/list/done/delete/quit）：add
待办内容：买牛奶
已添加：买牛奶

命令（add/list/done/delete/quit）：list
1. [ ] 买牛奶

命令（add/list/done/delete/quit）：done
要完成的序号：1
已完成：买牛奶

命令（add/list/done/delete/quit）：list
1. [x] 买牛奶

命令（add/list/done/delete/quit）：quit
再见
```

## 已知限制

- 数据只保存在本机 `task.json` 中，不支持多用户或云同步
- 只支持单进程操作，没有并发保护
- 如果 `task.json` 内容不是合法 JSON，程序目前会报错
- 暂不支持截止日期、优先级、搜索等功能

## 学习记录

- 建档日期：2026-12-25
- 正式学习周期：2026-12-28 ～ 2027-06-27
- 当前阶段：W1 · Python 与后端底座
- 本周目标：完成命令行待办工具（JSON 持久化、测试、README）