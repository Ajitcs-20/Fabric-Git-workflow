# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "jupyter",
# META     "jupyter_kernel_name": "python3.12"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "a2aab488-f5f7-46b5-b556-a8895a1c76ab",
# META       "default_lakehouse_name": "OneLake",
# META       "default_lakehouse_workspace_id": "848f1d10-6fbc-4bc2-9eee-8ac511ac4678",
# META       "known_lakehouses": [
# META         {
# META           "id": "a2aab488-f5f7-46b5-b556-a8895a1c76ab"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!
a = 4
b = 9
print(a+b)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

c = 4
d = 9
print(c - d)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import pandas as pd

print(pd.__version__)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

# Import library
import pandas as pd

# OneLake file path
file_path = "abfss://Dev@onelake.dfs.fabric.microsoft.com/OneLake.Lakehouse/Files/world_cup_results.xlsx"

# Read Excel file
df = pd.read_excel(file_path)

# Display first 5 rows
print(df.head())

# Display all data in notebook
display(df)

# Check columns and data types
print(df.info())

# Row and column count
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import pandas as pd

# Read Excel
df = pd.read_excel("/lakehouse/default/Files/world_cup_results.xlsx")

# Write as Parquet
df.to_parquet(
    "/lakehouse/default/Files/world_cup_results.parquet",
    index=False
)

print("Parquet file created successfully")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }
