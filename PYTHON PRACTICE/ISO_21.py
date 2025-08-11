import pandas as pd
file_path='Z:\ISO_backup\List of Deliverables.xlsx'
# Read the Excel file
df = pd.read_excel(file_path)

# Display the first few rows of the dataframe
print(df)