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
import pandas as pd

data = {
    "Age": [22, 25, 30, 25, None, 35],
    "Salary": [25000, 30000, 45000, 30000, 40000, None],
    "Experience": [1, 2, 5, 2, 4, 7],
    "Purchased": ["No", "Yes", "Yes", "Yes", "No", "Yes"]
}

dataset = pd.DataFrame(data)
#
#
# * Tasks *
#1. Statistical summary
dataset.describe()
#
#Find the following for numerical columns:
#- Mean/average
dataset.mean()

#- Standard deviation
dataset.std()

#- Minimum and maximum
dataset.min()
dataset.min() #example: dataset["Salary"].max()


#- 25th, 50th and 75th percentiles
dataset.quantile(0.25)
dataset.median()
dataset.quantile(0.75)
                # What does percentile mean? and its significance
                # A percentile tells us the value below which a certain percentage of observations fall.

#2. Target distribution

#The target column is Purchased.

#- Count how many Yes and No records exist.

#- Calculate their respective percentages.
#- Determine whether the target classes are balanced.
#3. Identify feature types
#
#Separate the columns into:
#- Numerical features
#- Categorical features
#- Target variable
#4. Unique values
#
#Find the number of unique values in each column.
#
#5. Interpret the dataset
#
#Answer these questions:
#- Which numerical column has missing values?
#- Which feature has the highest maximum value relative to its own range?
#- Is the target distribution balanced?
#- Do you notice any potential data-quality concerns?