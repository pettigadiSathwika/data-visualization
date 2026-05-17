import pandas as pd
import matplotlib.pyplot as plt

# Load Titanic dataset
data = pd.read_csv("data/titanic.csv")

# Print first 5 rows
print(data.head())

# -----------------------------------
# BAR CHART - Gender Distribution
# -----------------------------------

gender_count = data['Sex'].value_counts()

plt.figure(figsize=(5,5))

plt.bar(
    gender_count.index,
    gender_count.values
)

plt.xlabel("Gender")
plt.ylabel("Count")
plt.title("Gender Distribution in Titanic Dataset")

plt.show()

# -----------------------------------
# HISTOGRAM - Age Distribution
# -----------------------------------

plt.figure(figsize=(7,5))

plt.hist(
    data['Age'].dropna(),
    bins=10
)

plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution in Titanic Dataset")

plt.show()