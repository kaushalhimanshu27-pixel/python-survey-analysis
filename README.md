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

## Running the Script

```bash
pip install pandas
python clean_data.py
python regression.py
```

The script prints the duplicate count and the final shape, and saves the cleaned data to `student-mat-clean.csv`.
