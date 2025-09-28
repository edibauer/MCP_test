import pandas as pd
import os 
from datetime import datetime

# time
now = datetime.now()
timestamp = now.strftime("%Y%m%d_%H%M%S")

# files
output_dir = "MCP_CDL" # dir
filename_txsta = f"0369_TXSTA_DEV_{timestamp}_pruebaMCP.txt" # filename
filename_txta = f"0369_TXTA_DEV_{timestamp}_pruebaMCP.txt" # filename

df_test = pd.read_csv("info.txt", delimiter="|", encoding="latin-1")

# remove .0
df_test["ORDERID"] = df_test["ORDERID"].astype(int)

# remove ,
df_test["LINENUMBER"] = df_test["LINENUMBER"].str.replace(",", "")

# df_txta
df_txta = df_test[["ORDERID", "LINENUMBER", "SUBLINENUMBER", "EVENTTYPE"]]
df_txta["PAYEEID"] = "M-" + df_test["EVENTTYPE"].astype(str)

# create dir
os.makedirs(output_dir, exist_ok=True)
print(f"Directory '{output_dir}' ensured to exist.")

# pahts to export
full_path_txsta = os.path.join(output_dir, filename_txsta)
full_path_txta = os.path.join(output_dir, filename_txta)

# export
df_test.to_csv(full_path_txsta, index=False, sep=",", encoding="latin-1")
df_txta.to_csv(full_path_txta, index=False, sep=",", encoding="latin-1")

print(f"Exported df_test to: {full_path_txsta}")
print(f"Exported df_txta to: {full_path_txta}")
