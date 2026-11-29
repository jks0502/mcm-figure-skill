"""结果图样板：统一风格，导出矢量 PDF。数据为演示用的虚构值。"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

sns.set_theme(context="paper", style="whitegrid", palette="colorblind")
plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42})

x = np.arange(1, 11)
fig, ax = plt.subplots(figsize=(6.0, 3.2))  # 英寸，接近论文版心宽度
ax.plot(x, 0.9 * np.exp(-x / 6) + 0.10, "o-", label="Baseline")
ax.plot(x, 0.9 * np.exp(-x / 3) + 0.05, "s--", label="Our model")
ax.set_xlabel("Week")
ax.set_ylabel("Prediction error (demo)")
ax.legend(frameon=False)
fig.savefig(Path(__file__).with_name("plot_example.pdf"), bbox_inches="tight")
