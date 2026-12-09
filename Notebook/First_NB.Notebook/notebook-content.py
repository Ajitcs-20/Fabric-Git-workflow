# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "0ac81e44-a3ac-4466-8212-fe6984a0d2fd",
# META       "default_lakehouse_name": "onelake",
# META       "default_lakehouse_workspace_id": "29d81334-e21e-4a83-951c-7b220f7dfcf1",
# META       "known_lakehouses": [
# META         {
# META           "id": "0ac81e44-a3ac-4466-8212-fe6984a0d2fd"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Import library
import pandas as pd

# OneLake file path
file_path = "abfss://prod@onelake.dfs.fabric.microsoft.com/onelake.Lakehouse/Files/world_cup_results.xlsx"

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
# META   "language_group": "synapse_pyspark"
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
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

import os
import pandas as pd

# File paths
excel_path = "/lakehouse/default/Files/world_cup_results.xlsx"
main_parquet_path = "/lakehouse/default/Files/world_cup_results.parquet"
append_parquet_path = "/lakehouse/default/Files/world_cup_incremental.parquet"
watermark_path = "/lakehouse/default/Files/world_cup_watermark.parquet"

# 1. Read Excel & ensure Year is numeric
df = pd.read_excel(excel_path)
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df = df.dropna(subset=["Year"])
df["Year"] = df["Year"].astype(int)

# 2. Write full dataset as main Parquet
df.to_parquet(main_parquet_path, index=False)

# 3. Read last processed Year from Watermark table
if os.path.exists(watermark_path):
  wm_df = pd.read_parquet(watermark_path)
  last_processed_year = int(wm_df["last_processed_year"].iloc[0])
else:
  last_processed_year = None

# 4. Find all sorted unique years and determine the next year to process
available_years = sorted(df["Year"].unique())

if last_processed_year is None:
  # First run: pick the earliest year in the dataset
  next_years = available_years
else:
  # Subsequent runs: find years strictly greater than the watermark
  next_years = [y for y in available_years if y > last_processed_year]

if not next_years:
  print(
      f"No new years to process. Current watermark is at {last_processed_year}."
  )
else:
  target_year = next_years[0]  # Pick the single next year in sequence
  df_next = df[df["Year"] == target_year]

  # 5. Append target_year rows to the incremental Parquet file
  if os.path.exists(append_parquet_path):
    existing_df = pd.read_parquet(append_parquet_path)
    combined_df = pd.concat([existing_df, df_next], ignore_index=True)
    combined_df.to_parquet(append_parquet_path, index=False)
  else:
    df_next.to_parquet(append_parquet_path, index=False)

  # 6. Update the Watermark table
  new_wm_df = pd.DataFrame({
      "last_processed_year": [target_year],
      "updated_at": [pd.Timestamp.now()],
  })
  new_wm_df.to_parquet(watermark_path, index=False)

  print(
      f"Appended {len(df_next)} rows for Year {target_year}. Watermark updated"
      f" to {target_year}."
  )


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# import os

# # Paths to reset
# append_parquet_path = "/lakehouse/default/Files/world_cup_incremental.parquet"
# watermark_path = "/lakehouse/default/Files/world_cup_watermark.parquet"

# files_to_remove = [append_parquet_path, watermark_path]

# for file_path in files_to_remove:
#   if os.path.exists(file_path):
#     os.remove(file_path)
#     print(f"Deleted: {file_path}")
#   else:
#     print(f"Not found (already clean): {file_path}")

# print("Reset complete. Ready for a fresh incremental run.")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql import SparkSession

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

SparkSession.builder.getOrCreate()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

bronze_path = f"abfss://prod@onelake.dfs.fabric.microsoft.com/onelake.Lakehouse/Files/world_cup_results.xlsx"

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.read.format("excel").load(bronze_path)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
