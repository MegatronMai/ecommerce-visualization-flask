from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pyecharts.charts import Bar, Line, Pie, Scatter, Radar, Boxplot, Timeline, Page
from pyecharts import options as opts

BASE = Path(__file__).resolve().parent
df = pd.read_csv(BASE / "data/ecommerce_sales_2025.csv", parse_dates=["订单日期"])
df = df.drop_duplicates("订单编号").query("销售额 > 0 and 购买数量 > 0").copy()
df["月份"] = df["订单日期"].dt.to_period("M").astype(str)
df["利润率"] = np.where(df["销售额"] > 0, df["利润"] / df["销售额"], 0)

# matplotlib：折线、柱状、散点、箱线四联子图
fig, axes = plt.subplots(2, 2, figsize=(15, 10), constrained_layout=True)
monthly = df.groupby("月份")["销售额"].sum()
monthly.plot(ax=axes[0,0], marker="o", color="#2563EB", title="月度销售额趋势", label="销售额")
df.groupby("商品类别")["销售额"].sum().sort_values().plot.barh(ax=axes[0,1], color="#14B8A6", title="品类销售额")
axes[1,0].scatter(df["折扣率"], df["利润"], alpha=.35, color="#8B5CF6", label="订单")
axes[1,0].set(title="折扣与利润", xlabel="折扣率", ylabel="利润（元）"); axes[1,0].legend()
df.boxplot(column="利润", by="商品类别", ax=axes[1,1], grid=False)
axes[1,1].set(title="品类利润分布", xlabel="商品类别", ylabel="利润（元）")
for ax in axes.flat: ax.grid(alpha=.2); ax.tick_params(axis='x', rotation=25)
fig.suptitle("电商销售核心指标四联子图", fontsize=18)
fig.savefig(BASE / "static/images/matplotlib_subplots.png", dpi=180, bbox_inches="tight")

# pyecharts：Page 多图排版，包含 Tooltip、DataZoom、Legend 和 Timeline
line = Line().add_xaxis(monthly.index.tolist()).add_yaxis("销售额", monthly.round(2).tolist(), is_smooth=True)
line.set_global_opts(title_opts=opts.TitleOpts(title="月度销售额趋势"), tooltip_opts=opts.TooltipOpts(trigger="axis"), datazoom_opts=[opts.DataZoomOpts()])
category = df.groupby("商品类别")["销售额"].sum().sort_values(ascending=False)
bar = Bar().add_xaxis(category.index.tolist()).add_yaxis("销售额", category.round(2).tolist())
bar.set_global_opts(title_opts=opts.TitleOpts(title="品类销售额"), tooltip_opts=opts.TooltipOpts(), legend_opts=opts.LegendOpts())
pie_data = df.groupby("销售渠道")["销售额"].sum()
pie = Pie().add("销售渠道", [list(z) for z in zip(pie_data.index, pie_data.round(2))], radius=["35%","65%"])
timeline = Timeline()
for month, part in df.groupby(df["订单日期"].dt.month):
    s=part.groupby("商品类别")["销售额"].sum().sort_values(ascending=False)
    timeline.add(Bar().add_xaxis(s.index.tolist()).add_yaxis("销售额",s.round(2).tolist()).set_global_opts(title_opts=opts.TitleOpts(title=f"{month}月品类销售额"),tooltip_opts=opts.TooltipOpts()), f"{month}月")
Page(layout=Page.SimplePageLayout).add(line, bar, pie, timeline).render(str(BASE / "static/interactive_charts.html"))

