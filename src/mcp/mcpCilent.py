import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_community.chat_models.tongyi import ChatTongyi


async def main():
    client = MultiServerMCPClient(
        {
            "weather": {
                "transport": "streamable_http",
                "url": "http://localhost:8000/mcp/"
            }
        }
    )

    # 异步获取工具
    tools = await client.get_tools()

    # 创建agent (修正了temperature拼写错误)
    agent = create_react_agent(
        model=ChatTongyi(model_name="qwen-turbo", temperature=0.1),
        tools=tools
    )

    # 异步调用
    math_response = await agent.ainvoke({"messages": "杭州天气怎么样？"})
    print(math_response)


# 运行异步主函数
if __name__ == "__main__":
    asyncio.run(main())