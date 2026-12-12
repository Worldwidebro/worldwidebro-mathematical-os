from mcp.server.fastmcp import FastMCP
from .kernel import execute,OPERATIONS
mcp=FastMCP("Worldwidebro Mathematical OS")
@mcp.tool()
def mathematical_operations()->list[str]:
    return list(OPERATIONS)
@mcp.tool()
def mathematical_execute(operation:str,arguments:dict)->dict:
    """Execute an allowlisted bounded mathematical operation."""
    return execute(operation,arguments)
if __name__=="__main__": mcp.run(transport="stdio")
