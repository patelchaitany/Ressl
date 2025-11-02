from fastmcp import FastMCP

server = FastMCP("Demo")

@server.tool()
def say_hello(name:str) -> str:
    return f"hello {name}"

if __name__ == "__main__":
    server.run(transport="streamable-http")