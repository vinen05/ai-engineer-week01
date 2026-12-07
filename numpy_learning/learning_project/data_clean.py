import pandas as pd
import numpy as np

df = pd.read_csv("indian_employee_data.csv")

print("Missing values in each column")
print(df.isnull().sum())

print("\nInfinity values before cleaning:")
print(df.isin([np.inf, -np.inf]).sum())

# Replace infinity values with NaN
df = df.replace([np.inf, -np.inf], np.nan)

# Remove duplicate records
df = df.drop_duplicates()

# Replace negative salaries
df['Salary (INR)'] = np.where(df['Salary (INR)'] < 0,df['Salary (INR)'].mean(), df['Salary (INR)'])

# Fill missing salary & performance rating values
df['Salary (INR)'] = df['Salary (INR)'].fillna(df['Salary (INR)'].mean())
df['Performance Rating'].fillna(df['Performance Rating'].mean())
df['Experience (Years)'].fillna(df['Experience (Years)'].mean())

# Fill remaining numerical missing values
df = df.fillna(df.mean(numeric_only=True))

# Fill missing categorical values
categorical_cols = df.select_dtypes(
    include=["object", "string", "category"]
).columns

for col in categorical_cols:
    mode = df[col].mode()

    if not mode.empty:
        df[col] = df[col].fillna(mode.iloc[0])

# Detect salary outliers using 3 standard deviations
salary_mean = df['Salary (INR)'].mean()
salary_std = df['Salary (INR)'].std()

lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)

# Remove rows where salary is too high or too low
df = df[df["Salary (INR)"].between(lower_bound, upper_bound)]

# Round selected numerical columns
columns = [
    "Salary (INR)",
    "Performance Rating",
    "Experience (Years)"
]

df[columns] = df[columns].round(1)

# Reset index
df = df.reset_index(drop=True)

# Validate cleaned data
print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nRemaining infinity values:")
print(df.isin([np.inf, -np.inf]).sum())

print("\nRemaining duplicate records:")
print(df.duplicated().sum())

print("\nCleaned dataset shape:", df.shape)

# Export cleaned dataset
df.to_csv("cleaned_indian_employee_data.csv", index=False)

print("\nData is successfully cleaned.")