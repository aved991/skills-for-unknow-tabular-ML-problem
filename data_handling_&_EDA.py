# Dataset Inspection

#- train.csv — features and target labels.
#- test.csv — features without target labels.
#- sample_submission.csv — required submission structure.
#
# What Python commands would you use to:

# 1. Display the first five rows.
import pandas as pd

dataset=pd.read_csv("<filename.csv>")
dataset.head(5)

# 2. Find the number of rows and columns.

dataset.shape

# 3. Check column names and data types.

dataset.columns
dataset.info()

# 4. Count missing values in each column.

dataset.isnull()
dataset.isnull().sum() # displays columns & their total null values

# 5. Check whether duplicate rows exist.

dataset.duplicated() # only identifies duplicate rows
dataset.duplicated().sum() # identifies & shows

#
#

