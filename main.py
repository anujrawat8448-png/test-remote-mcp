from fastmcp import FastMCP

app = FastMCP("anuj")

@app.tool
def add_random_number(a: int, b: int):
    """add two numbers"""
    return a + b

if __name__ == "__main__":
    app.run(transport="http",host='0.0.0.0', port=8000)  # ← Add this