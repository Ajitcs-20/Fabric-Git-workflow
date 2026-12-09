# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "jupyter",
# META     "jupyter_kernel_name": "python3.12"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

import pandas as pd

# Sample watermark table
df = pd.DataFrame({
    "Year": [1930, 1930, 1930, 1930, 1930],
    "Location": ["A", "B", "C", "D", "E"]
})

print(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import pandas as pd

watermark_df = pd.DataFrame({
    "WatermarkYear": [1930]
})

print(watermark_df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

new_row = pd.DataFrame({"WatermarkYear": [1931]})

watermark_df = pd.concat([watermark_df, new_row], ignore_index=True)

print(watermark_df)

# CELL ********************

