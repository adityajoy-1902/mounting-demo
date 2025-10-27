# main.py
import asyncio
from tools import my_server   # Import the shared server
import tools.summarize_tool   # Import each tool file so decorators run
import tools.sentiment_tool

async def list_tools(server):
    print("\n✅ Registered tools:")
    tools = await server.get_tools()
    for name in tools:
        print(f"  • {name}")

if __name__ == "__main__":
    asyncio.run(list_tools(my_server))
    print("\n🚀 Starting MCP Server at http://127.0.0.1:3000\n")
    my_server.run(transport = "http",host="127.0.0.1", port=3000)

