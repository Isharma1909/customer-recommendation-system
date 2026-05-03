import pandas as pd

# Load data
df = pd.read_excel('E:/Git/customer-recommendation-system/data/online_retail_II.xlsx',
                   sheet_name='Year 2010-2011')

# Remove null CustomerID
df = df[df['Customer ID'].notna()]

# Convert types
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['CustomerID'] = df['Customer ID'].astype(int)

# Remove invalid values
df = df[df['Quantity'] > 0]
df = df[df['Price'] > 0]

# Remove duplicates
df = df.drop(columns=["Customer ID"])

# Feature engineering
df['TotalPrice'] = df['Quantity'] * df['Price']

# Save cleaned data
df.to_csv('data/cleaned_data.csv', index=False)

print("Data cleaned successfully")

