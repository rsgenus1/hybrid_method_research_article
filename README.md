# A Hybrid Approach to Teaching Precalculus: Integrating Direct Instruction and Active Learning

José Alejandro Aburto and Pablo Quijada Zamora

[Read the manuscript (PDF)](manuscript/Hybrid_M1_Authors.pdf) · [LaTeX source](manuscript/Hybrid_M1_Authors.tex)

[Practice guide (PDF)](teaching/M1_Independent_Practice.pdf) · [Guide source](teaching/M1_Independent_Practice.tex)

This working paper describes how precalculus students can try a problem in class, get guidance at a difficult step and continue independently. The guide includes student exercises, instructor notes and a planning template.

The study compares exam results across four sections. Each instructor taught one format, so the comparison cannot isolate an effect of the teaching method. The study did not directly assess independent study skills.

To build the paper, run `pdflatex Hybrid_M1_Authors.tex` twice from the `manuscript` directory with the included class file. Individual student records are confidential.

## Aggregate data and reproducibility


[Analysis script](analysis/reproduce.py)

Run `python3 analysis/reproduce.py` with Python 3.8 or later. No packages are required.

* [data/exams.csv](data/exams.csv) has one row per section and exam. T1 and T2 used lectures. H1 and H2 used the hybrid approach. Enrollment repeats across exams. Divide grade_sum by present for each plotted mean. Pool sums and counts within each format before dividing. The recorded absence code 1.0 is excluded from sums and counts of those present.
* [data/all_four.csv](data/all_four.csv) includes only students who sat all four exams. Each row pools two sections. The columns sum1 through sum4 give the total grades for each exam among the same n students. The final three columns report the median individual slope and counts of strictly positive and zero slopes.

Totals were recovered from aggregate counts and means at the original one-decimal grade precision. Differences are hybrid minus lecture, calculated before rounding. For the sensitivity analysis, the script preserves the original exam numbers.

The mean of the individual slopes equals the slope of the group means for a fixed cohort. Individual slope medians and sign counts are supplied summaries and cannot be derived from the totals. The equal-section weighting check requires additional section-level information. The files exclude individual records and section-level breakdowns of the fixed cohort to limit disclosure through subtraction.
