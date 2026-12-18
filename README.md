# Student Performance: Data Cleaning and Regression

Cleaning and analysis of a survey dataset on secondary school students' maths performance, using Python (pandas, matplotlib, statsmodels).

## Data

- Source: [UCI Machine Learning Repository, Student Performance dataset](https://archive.ics.uci.edu/dataset/320/student+performance)
- Citation: Cortez, P. (2008). Student Performance [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T
- License: CC BY 4.0 (Creative Commons Attribution 4.0 International)
- The CSV is not included in this repo. Download `student-mat.csv` from the source and place it in the same folder as `clean_data.py`.

## Method

- **Source and size:** The data comes from the UCI Machine Learning Repository. It contains 395 students from two Portuguese secondary schools, with 33 attributes covering demographics, study habits, and grades.
- **Loading:** The file is semicolon-separated, so it was loaded with `sep=";"`.
- **Checks:** Missing values were checked for each column. No missing values were found.
- **Cleaning:** No rows needed to be dropped for missing final grades (G3), and no duplicate rows were found. The original data was left unchanged, and the cleaned version was saved as a separate file.
- **Limitations:** The data covers one subject (mathematics) at two schools, so the findings may not generalise. The survey answers are self-reported, which can be affected by memory errors and social desirability bias.

## Results

A multiple linear regression predicted final grade (G3) from weekly study time, past class failures, and absences (n = 395).

- **Past failures** was the only clear predictor. Each additional past failure was associated with about 2.2 fewer points on the final grade (p < 0.001), holding the other variables constant.
- **Study time** was associated with a 0.22-point increase per step on the 1 to 4 study-time scale, but this was not statistically significant (p = 0.41).
- **Absences** showed a small positive association (0.03 points per absence), also not significant (p = 0.21).

The model explains about 13% of the variation in final grades (R² = 0.135). Final grades are strongly related to earlier-period grades (G1 and G2), which are excluded here to focus on behavioural factors.

**Caveats:** These are associations, not causes. The residuals are not normally distributed (skew of -0.70), so the p-values should be treated as approximate. The survey measures are self-reported.

## Running the Script

```bash
pip install pandas statsmodels
python clean_data.py
python regression.py
```

`clean_data.py` prints the duplicate count and the final shape, and saves the cleaned data to `student-mat-clean.csv`. `regression.py` prints the model summary (coefficients, p-values, R²) to the console.
