import pandas as pd
import statsmodels.api as sm

# Load the raw data(semicolon-separated)
# Make sure 'student-mat.csv' is uploaded to your current environment
df = pd.read_csv("student-mat.csv", sep=";")

# Predictors: weekly study time, past class failures, and absences
X = df[["studytime", "failures", "absences" ]]
X = sm.add_constant(X)  # adds an intercept term
y = df["G3"]   # final grade 0 to 20

model = sm.OLS(y,X).fit()
print(model.summary())