import pandas as pd

# 1. Load the dataset
file_name = 'superstore.csv'
df = pd.read_csv(file_name, encoding='latin-1')

# 2. Identify and print column names to debug
print("--- Column Names in your dataset ---")
print(df.columns.tolist())
print("------------------------------------")

# 3. Handle missing values
df.dropna(inplace=True)

# 4. Drop duplicate rows
df.drop_duplicates(inplace=True)

# 5. Convert Date column
# Look at the list printed in the terminal. If your date column is named 
# 'Order Date', keep the code below as is. If it is different (e.g., 'Order.Date'), 
# change the string below to match it exactly.
date_column = 'Order.Date' 

if date_column in df.columns:
    df[date_column] = pd.to_datetime(df[date_column])
    print(f"Successfully converted '{date_column}' to datetime.")
else:
    print(f"Column '{date_column}' not found. Please check the list above and update the code.")

# 6. Export to CSV
df.to_csv('cleaned_superstore.csv', index=False)
print("Task complete! Cleaned data saved as 'cleaned_superstore.csv'.")