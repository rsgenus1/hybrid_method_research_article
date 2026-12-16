"""Reproduce descriptive results from group totals. Python 3.8+."""
import csv
from fractions import Fraction as F
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(filename):
    with (DATA / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def slope(grades, omit=0):
    indices = [i for i in grades if i != omit]
    center = F(sum(indices), len(indices))
    return sum((i-center)*grades[i] for i in indices) / sum(
        (i-center)**2 for i in indices)


exams = rows("exams.csv")
print("Section means for the figure")
for row in exams:
    mean = F(row["grade_sum"]) / int(row["present"])
    print(row["section"], row["exam"], f"{float(mean):.6f}")

print("Exam | Lecture (present/enrolled, mean) | Hybrid | Difference")
for i in range(1, 5):
    means = []
    cells = []
    for prefix in ("T", "H"):
        group = [r for r in exams if r["section"].startswith(prefix)
                 and int(r["exam"]) == i]
        present = sum(int(r["present"]) for r in group)
        enrolled = sum(int(r["enrolled"]) for r in group)
        mean = sum(F(r["grade_sum"]) for r in group) / present
        means.append(mean)
        cells.append(f"{present}/{enrolled} {float(mean):.2f}")
    print(i, *cells, f"{float(means[1]-means[0]):+.2f}", sep=" | ")

print("All four exams: format, n, means, mean slope, positive (%)")
groups = {}
for row in rows("all_four.csv"):
    n = int(row["n"])
    grades = {i: F(row[f"sum{i}"])/n for i in range(1, 5)}
    groups[row["format"]] = grades
    print(row["format"], n, *(f"{float(y):.3f}" for y in grades.values()),
          f"{float(slope(grades)):.3f}", f"{int(row['positive_slopes'])/n:.1%}")

gaps = {i: groups["Hybrid"][i]-groups["Lecture"][i] for i in range(1, 5)}
print("All-four gaps:", *(f"{float(g):+.2f}" for g in gaps.values()))
print("Slope gaps (omit none, 1, 2, 3, 4):",
      *(f"{float(slope(gaps, i)):.3f}" for i in range(5)))
