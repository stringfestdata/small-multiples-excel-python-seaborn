import seaborn as sns

pay = xl("Salaries[#All]", headers=True)
sns.set_theme(style="whitegrid")
g = sns.relplot(
    data=pay, x="Year", y="SalaryK",
    col="Department", col_wrap=3,
    kind="line", marker="o", color="#cf3338",
    height=2.5, aspect=1.15
)
g.set_titles("{col_name}")
g.set_axis_labels("", "Salary ($1,000s)")
g.set(xticks=[2020, 2023, 2025], ylim=(60, 100))
g.figure.tight_layout()
g.figure
