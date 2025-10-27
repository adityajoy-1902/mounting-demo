# # main.py
# from fastmcp import FastMCP
# from tools.summarize_server import summarize_mcp
# from tools.sentiment_server import sentiment_mcp

# main_mcp = FastMCP("orchestrator")

# # Mount the subservers (dynamic composition)
# print("🔧 Mounting summarize server...")
# main_mcp.mount(summarize_mcp, prefix="sum")

# print("🔧 Mounting sentiment server...")
# main_mcp.mount(sentiment_mcp, prefix="sent")

# # Optional: Log all available tools and resources
# def list_tools(server: FastMCP):
#     print("\n✅ Mounted servers and tools:")
#     for tool_name, tool_obj in server.tools.items():
#         print(f"  • {tool_name} → {tool_obj.description or 'no description'}")

# if __name__ == "__main__":
#     list_tools(main_mcp)
#     print("\n🚀 Starting FastMCP Orchestrator at http://127.0.0.1:3000\n")
#     main_mcp.run(host="127.0.0.1", port=3000)


# main.py
# from fastmcp import FastMCP
# from tools.summarize_server import summarize_mcp
# from tools.sentiment_server import sentiment_mcp

# main_mcp = FastMCP("orchestrator")

# print("🔧 Mounting summarize server...")
# main_mcp.mount(summarize_mcp, prefix="sum")

# print("🔧 Mounting sentiment server...")
# main_mcp.mount(sentiment_mcp, prefix="sent")

# def list_tools(server: FastMCP):
#     print("\n✅ Mounted servers and tools:")
#     # ✅ Use get_tools() instead of accessing .tools
#     for tool in server.get_tools():
#         print(f"  • {tool.name} → {tool.description or 'no description'}")

# if __name__ == "__main__":
#     list_tools(main_mcp)
#     print("\n🚀 Starting FastMCP Orchestrator at http://127.0.0.1:3000\n")
#     main_mcp.run(host="127.0.0.1", port=3000)




# main.py
# import asyncio
# from fastmcp import FastMCP
# from tools.summarize_server import summarize_mcp
# from tools.sentiment_server import sentiment_mcp

# main_mcp = FastMCP("orchestrator")

# print("🔧 Mounting summarize server...")
# main_mcp.mount(summarize_mcp, prefix="sum")

# print("🔧 Mounting sentiment server...")
# main_mcp.mount(sentiment_mcp, prefix="sent")

# async def list_tools(server: FastMCP):
#     print("\n✅ Mounted servers and tools:")
#     tools = await server.get_tools()   # May return dict or list depending on FastMCP version
#     if isinstance(tools, dict):
#         for name, tool in tools.items():
#             desc = getattr(tool, "description", "") or "no description"
#             print(f"  • {name} → {desc}")
#     else:
#         # if it's just a list of names/strings
#         for name in tools:
#             print(f"  • {name}")

# if __name__ == "__main__":
#     asyncio.run(list_tools(main_mcp))
#     print("\n🚀 Starting FastMCP Orchestrator at http://127.0.0.1:3000\n")
#     main_mcp.run(transport = "http",host="127.0.0.1", port=3000)





import asyncio
from fastmcp import FastMCP
from tools.summarize_server import summarize_mcp
from tools.sentiment_server import sentiment_mcp

main_mcp = FastMCP("import-orchestrator")

async def setup():
    print("📦 Importing summarize and sentiment servers...")
    await main_mcp.import_server(summarize_mcp, prefix="sum")
    await main_mcp.import_server(sentiment_mcp, prefix="sent")

    tools = await main_mcp.get_tools()
    print("\n✅ Tools available after import:")
    for name in tools:
        print(f"  • {name}")

if __name__ == "__main__":
    asyncio.run(setup())
    print("\n🚀 Starting Imported Orchestrator at http://127.0.0.1:3001\n")
    main_mcp.run(transport = "http",host="127.0.0.1", port=3001)
