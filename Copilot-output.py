import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, FuncFormatter
df = xl("Salaries[#All]", headers=True)
g = sns.relplot(data=df, x="Year", y="SalaryK", col="Department", col_wrap=3, kind="line", marker="o", color="red", height=2.6, aspect=1.2, facet_kws={"ylim": (60, 100)})
g.set_titles("{col_name}")
g.set_axis_labels("Year", "Salary ($ thousands)")
for ax in g.axes.flat:
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{int(v)}"))
    ax.tick_params(axis="x", rotation=45)
g.figure.tight_layout()
g.figure
