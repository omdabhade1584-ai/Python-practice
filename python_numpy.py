import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

df.to_csv("students.csv", index=False)

print("CSV file created successfully!")

print("First 2 rows:")
print(df.head(2))

print("\nStudent Names:")
print(df["Name"])

print("\nAverage Marks:")
print(df["Marks"].mean())