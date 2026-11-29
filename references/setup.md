# 工具安装

## 先找已装的位置

工具可能装在非默认位置（如虚拟环境、D 盘），先找再装：

1. 读用户的说明文件（`CLAUDE.md`、项目或工具箱里的 README），看是否记录了安装位置。
2. 按下表检查。系统 Python 导入 seaborn 失败时，再找有没有专门的虚拟环境。
3. 还是找不到才安装。下载或安装前先征得用户同意，安装位置按用户的偏好。

装好后把位置记进用户的说明文件（例如“画图工具：Seaborn 在 `<venv>\Scripts\python.exe`，draw.io 在 `<路径>\draw.io.exe`”），下次会话就不用重新找。

## 检查与安装

| 工具 | 检查 | 安装 |
|---|---|---|
| Matplotlib、Seaborn | `<python> -c "import matplotlib, seaborn"` | `pip install matplotlib seaborn`（建议装在虚拟环境） |
| TikZ | `kpsewhich tikz.sty` | 安装 TeX 发行版（MiKTeX / TeX Live），含 `pgf` 包 |
| draw.io 桌面版 | `drawio --version`；Windows 上查找 `draw.io.exe`（常在 `Program Files\draw.io` 或自定义目录，通常不在 PATH） | https://github.com/jgraph/drawio-desktop/releases |
| PowerPoint | 已安装的 Office（`POWERPNT.EXE`） | — |
| frontend-design | Claude 插件列表 | 添加 `frontend-design` 插件 |
| Canva MCP | Claude 插件列表 | 添加 Canva 插件，用户登录自己的账号授权 |

插件添加后需新开会话。
