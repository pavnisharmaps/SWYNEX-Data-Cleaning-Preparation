
import pandas as pd
import os

# Define the dataset path
file_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "student_study_habits_ai_impact.csv"
)
  # Load the original dataset
df = pd.read_csv(file_path)

print("Dataset loaded successfully!")

# Display dataset dimensions
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])
# Display first five records
print("\nFirst five records:")
print(df.head())
# Create a copy of original dataset
cleaned_df = df.copy()

# Identify numerical columns
numeric_columns = cleaned_df.select_dtypes(
    include='number'
).columns

# Fill missing values with median
for column in numeric_columns:
    cleaned_df[column] = cleaned_df[column].fillna(
        cleaned_df[column].median()
    )

print("\nMissing values handled!")

print(cleaned_df.isnull().sum())
# Remove duplicate records
cleaned_df = cleaned_df.drop_duplicates()

# Remove duplicate Student IDs
cleaned_df = cleaned_df.drop_duplicates(
    subset=['Student_ID']
)

# Remove unnecessary spaces
cleaned_df['Student_ID'] = (
    cleaned_df['Student_ID'].str.strip()
)

cleaned_df['AI_Usage_Purpose'] = (
    cleaned_df['AI_Usage_Purpose'].str.strip()
)

print("\nDuplicates and text cleaned!")
# Save cleaned dataset
output_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "cleaned_dataset.csv"
)

cleaned_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Original shape:", df.shape)
print("Cleaned shape:", cleaned_df.shape)