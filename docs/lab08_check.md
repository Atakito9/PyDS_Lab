# Lab 8 – result check (2026-12-04)

**Result: 6/6**

- [OK] Part 2 – NumPy: arrays, array vs list, vectorized computations, groups
- [OK] Part 3 – plots that answer a question + bar_chart, hist_chart, scatter_chart
- [OK] src/viz.py – bar_chart, hist_chart, scatter_chart work
- [OK] main.ipynb uses src.viz + NumPy and runs from top to bottom
- [OK] 3 plots in results/figures + 3 '# Finding:' lines (you have 3 and 3)
- [OK] pandas (5.1–5.3) + your 8 sentences (4.4, 5.4)

## Plots
- results/figures/area_hist_pyrenees_orientales.png
- results/figures/area_vs_natura2k.png
- results/figures/top5_area_by_admlvl3.png

## MY_QUESTION
How does burned area relate to region and Natura 2000 coverage across the dataset?

## EXPLAIN_ARRAY
NumPy arrays support fast vectorized math, boolean filtering, and statistical methods like .mean() without writing manual loops over Python lists.

## EXPLAIN_MASK
A boolean mask selects only the elements where the condition or flag is True, so speed[legendary] keeps only the speeds of legendary Pokémon.

## EXPLAIN_PLOTS
I used a bar chart to compare group means, a histogram to compare one group's distribution against the rest, and a scatter plot to check the relationship between two numeric columns.

## PANDAS_WHAT
Pandas is a Python tabular data library built on top of NumPy arrays that organizes rows and columns into DataFrames and Series with labels for fast grouping, filtering, and summary statistics.

## PANDAS_BETTER
Pandas handles grouping, sorting, cross-tabulations, summary statistics, and filtered subsets with built-in methods instead of manual loops, list comprehensions, and index tracking.

## PANDAS_WORSE
Pandas adds table overhead and memory cost that is unnecessary for simple math, tiny scripts, raw numerical kernels, or datasets much larger than available RAM where streaming or SQL/polars/Spark fits better.

## NEXT_STEP
I would learn SQL and Seaborn next to query larger structured datasets cleanly and build clearer statistical visualizations.
