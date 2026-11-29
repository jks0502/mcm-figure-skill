# mcm-figure

一个 Claude Code skill：数学建模竞赛和论文的画图流程。按图的类型选工具，生成源文件、导出矢量图并自查。

| 图 | 工具 |
|---|---|
| 数据结果图 | Matplotlib + Seaborn |
| 带公式的示意图 | TikZ |
| 框架图、流程图 | draw.io |
| 简单草稿 | PowerPoint |
| 备忘录版式、背景图 | frontend-design + Canva MCP |

## 安装

```bash
git clone https://github.com/jks0502/mcm-figure-skill.git ~/.claude/skills/mcm-figure
```

新开会话后直接说需求（例如“画一张总框架图”），或输入 `/mcm-figure`。依赖工具见 [references/setup.md](references/setup.md)。

## 结构

```
SKILL.md       流程与规则
assets/        Python、TikZ、draw.io 样板
references/    工具安装说明
```
