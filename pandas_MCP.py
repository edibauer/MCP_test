from mcp.server.fastmcp import FastMCP
from typing import Dict, Any
import pandas as pd
import os 
from datetime import datetime

# Create a global FastMCP server instance
mcp = FastMCP("crear_cdl")

@mcp.tool()
def crear_cdl(txt_file: str) -> Dict[str, Any]:
    """
    A partir de un archivo, crea los cdl txsta y txta. Hace limpieza de datos

    Args:
        file: ubicacion del archivo

    Returns:
        Dict[str, Any]: Creacion de los archivos
    """
    try:
        # time
        now = datetime.now()
        timestamp = now.strftime("%Y%m%d_%H%M%S")

        # files
        output_dir = "MCP_CDL" # dir
        filename_txsta = f"0369_TXSTA_DEV_{timestamp}_{txt_file}_pruebaMCP.txt" # filename
        filename_txta = f"0369_TXTA_DEV_{timestamp}_{txt_file}_pruebaMCP.txt" # filename

        df_test = pd.read_csv(txt_file, delimiter="|", encoding="latin-1")

        # remove .0
        df_test["ORDERID"] = df_test["ORDERID"].astype(int)

        # remove ,
        df_test["LINENUMBER"] = df_test["LINENUMBER"].str.replace(",", "")

        # df_txta
        df_txta = df_test[["ORDERID", "LINENUMBER", "SUBLINENUMBER", "EVENTTYPE"]]
        df_txta["PAYEEID"] = "M-" + df_test["EVENTTYPE"].astype(str)

        # create dir
        os.makedirs(output_dir, exist_ok=True)
        # print(f"Directory '{output_dir}' ensured to exist.")

        # pahts to export
        full_path_txsta = os.path.join(output_dir, filename_txsta)
        full_path_txta = os.path.join(output_dir, filename_txta)

        # export
        df_test.to_csv(full_path_txsta, index=False, sep=",", encoding="latin-1")
        df_txta.to_csv(full_path_txta, index=False, sep=",", encoding="latin-1")

        return {
            "txsta": f"{full_path_txsta}",
            "txta": f"{full_path_txta}"
        }

        # print(f"Exported df_test to: {full_path_txsta}")
        # print(f"Exported df_txta to: {full_path_txta}")
    except Exception as e:
        return {"error": str(e)}

def main():
    try:
        mcp.run()
    except KeyboardInterrupt:
        print("Server stopped by user.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
