from fastmcp import FastMCP


# 创建一个 FastMCP 服务器实例，变量名 mcp 非常重要，
# FastMCP Cloud 会用这个对象来启动服务器
mcp = FastMCP(name="Calculator MCP Server")


@mcp.tool
def add(a: float, b: float) -> float:
    """计算 a + b"""
    return a + b


@mcp.tool
def subtract(a: float, b: float) -> float:
    """计算 a - b"""
    return a - b


@mcp.tool
def multiply(a: float, b: float) -> float:
    """计算 a * b"""
    return a * b


@mcp.tool
def divide(a: float, b: float) -> float:
    """计算 a / b，当 b 为 0 时抛出错误"""
    if b == 0:
        # FastMCP 会把异常传递给调用方，模型可以据此提示用户
        raise ValueError("除数 b 不能为 0")
    return a / b


if __name__ == "__main__":
    # 本地开发调试用的启动方式
    # 会在 http://127.0.0.1:8000/mcp 暴露 MCP 端点
    mcp.run(transport="http", host="0.0.0.0", port=8000)