import numpy as np
import pandas as pd

# ==================================================
# QUESTION 1: FPL19 - NUMPY ARRAY ANALYZER
# ==================================================

print("\n========== QUESTION 1: NUMPY ARRAY ANALYZER ==========")

n = int(input("Enter number of elements: "))

numbers = list(map(int, input("Enter integers separated by space: ").split()))

if len(numbers) != n:
    raise ValueError("Please enter exactly", n, "integers")

arr = np.array(numbers)

print("\nMaximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", format(np.mean(arr), ".2f"))
print("Sliced Array:", arr[1::2])

new_arr = arr + 5

print("Array after adding 5:", new_arr)


# ==================================================
# QUESTION 2: FPL20 - PANDAS FILTERING AND SORTING
# ==================================================

print("\n========== QUESTION 2: PANDAS FILTERING ==========")

n = int(input("Enter number of students: "))

names = []
marks = []
attendance = []

for i in range(n):
    print("\nEnter details of student", i + 1)

    name, m, a = input("Enter Name, Marks and Attendance: ").split()

    names.append(name)
    marks.append(int(m))
    attendance.append(float(a))

df = pd.DataFrame({
    "Name": names,
    "Marks": marks,
    "Attendance": attendance
})

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

print("\nEligible Students:")

if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))
    print("\nTotal Eligible Students:", len(eligible))


# ==================================================
# QUESTION 3: FPL21 - MISSING VALUE CLEANING
# ==================================================

print("\n========== QUESTION 3: MISSING VALUE CLEANING ==========")

n = int(input("Enter number of records: "))

categories = []
values = []

for i in range(n):
    print("\nEnter record", i + 1)

    category, value = input("Enter Category and Value (NA if missing): ").split()

    categories.append(category)

    if value.upper() == "NA":
        values.append(float("nan"))
    else:
        values.append(float(value))

df = pd.DataFrame({
    "Category": categories,
    "Value": values
})

# Count missing values
missing_count = int(df["Value"].isna().sum())

# Fill missing values with category mean
df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)

print("\nMissing Values Filled:", missing_count)

# Calculate category averages
averages = df.groupby("Category")["Value"].mean().sort_index()

print("\nCategory Averages:")

for category, avg in averages.items():
    print(category, format(avg, ".2f"))

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned data saved to cleaned_data.csv")

print("\n========== ALL THREE QUESTIONS COMPLETED ==========")
