
# Load the Titanic dataset
import pandas as pd
import numpy as np
import time

# Inspect the dataset
df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

# Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
df = df.drop(columns=['Cabin'])

# Remove duplicates
df = df.drop_duplicates()

# Correct data types
df['Age'] = df['Age'].astype(float)
df['Fare'] = df['Fare'].astype(float)

# Filter data
print("\nPassengers above 30 years:")
print(df[df['Age'] > 30][['Name', 'Age', 'Fare']].head())

# Sort data
print("\nPassengers sorted by Fare:")
print(df.sort_values(by='Fare', ascending=False)[['Name', 'Fare']].head())

# Group and aggregate data
print("\nAverage Fare by Passenger Class:")
print(df.groupby('Pclass')['Fare'].mean())

print("\nPassenger Count by Gender:")
print(df.groupby('Sex')['PassengerId'].count())

# NumPy vectorised calculation
numbers = np.array([10, 20, 30, 40, 50])
result = numbers * 2

print("\nNumPy Result:")
print(result)

# Python loop calculation
loop_result = []

for num in numbers:
    loop_result.append(num * 2)

print("\nPython Loop Result:")
print(loop_result)
