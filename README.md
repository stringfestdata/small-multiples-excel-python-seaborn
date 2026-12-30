# Small multiples with Python in Excel and seaborn

Use one Python formula to create a panel for each category, give the panels a shared scale and control the number of panels in a row from an Excel cell.

[Read the Stringfest Analytics tutorial](https://stringfestanalytics.com/small-multiples-excel-python-seaborn/) · [Download the workbooks and examples (ZIP)](https://github.com/stringfestdata/small-multiples-excel-python-seaborn/archive/refs/heads/main.zip)

## Which workbook should I open?

| File | What you can do |
| --- | --- |
| [Start.xlsx](Start.xlsx) | Build the chart step by step. The fictional data is in the Salaries table on Data. Select B5 on Panels to begin. |
| [Solution.xlsx](Solution.xlsx) | Inspect the finished formula in B5 and change the layout or formatting. |
| [Copilot.xlsx](Copilot.xlsx) | Examine the editable formula created by Copilot’s `python-in-excel` skill in desktop Excel. Compare it with the formula in Solution.xlsx. |

## Follow along

1. Extract the ZIP. Open a working copy of Start.xlsx in [Excel with Python enabled](https://support.microsoft.com/en-us/excel/python/get-started-with-python-in-excel).
2. Open [Walkthrough.txt](Walkthrough.txt) and run one example at a time in the Python cell. Compare grouping by color with `hue` and grouping by panel with `col`.
3. In the last example, change the value in D2 to rearrange the same panels without editing the Python formula.

The manual examples work without Copilot. [Read me.txt](Read%20me.txt) includes instructions for running the skill with [Copilot.txt](Copilot.txt). [Copilot-output.py](Copilot-output.py) comes from a separate Excel for the web test using a plain-text prompt.

[View the finished chart](Panels.png) · [View the Python code](Panels.py) · [Download the sample data](Salaries.csv)

George Mount · [Stringfest Analytics](https://stringfestanalytics.com/)
