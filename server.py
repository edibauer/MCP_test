from mcp.server.fastmcp import FastMCP
from typing import Dict, Any

# Create a global FastMCP server instance
mcp = FastMCP("sumar")

@mcp.tool()
def sumar(a: int, b: int) -> Dict[str, Any]:
    """
    Suma 2 dos numeros y retorna su suma.

    Args:
        a (int): Primer numero.
        b (int): Segundo numero

    Returns:
        Dict[str, Any]: Un diccionario con la suma de los dos numeros.
    """
    try:
        result = a + b
        return {"sum": result}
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
