# 工具安装

先检查是否已装，缺什么装什么。安装位置按用户的偏好。

| 工具 | 检查 | 安装 |
|---|---|---|
| Matplotlib、Seaborn | `python -c "import matplotlib, seaborn"` | `pip install matplotlib seaborn`（建议装在虚拟环境） |
| TikZ | `kpsewhich tikz.sty` | 安装 TeX 发行版（MiKTeX / TeX Live），含 `pgf` 包 |
| draw.io 桌面版 | 查找 `draw.io` 可执行文件 | https://github.com/jgraph/drawio-desktop/releases |
| PowerPoint | 已安装的 Office | — |
| frontend-design | Claude 插件列表 | 添加 `frontend-design` 插件 |
| Canva MCP | Claude 插件列表 | 添加 Canva 插件，用户登录自己的账号授权 |

插件添加后需新开会话。
