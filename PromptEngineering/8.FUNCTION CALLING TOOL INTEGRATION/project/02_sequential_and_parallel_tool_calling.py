"""
02_sequential_and_parallel_tool_calling.py
-------------------------------------------
Demonstrates:
1. Sequential Multi-Tool Workflows.
2. Asynchronous Parallel Tool Execution (`asyncio.gather`).
3. Tool Output Aggregation.
"""

import asyncio
from typing import Dict, Any, List

class ToolSuite:
    @staticmethod
    async def fetch_stock_price(symbol: str) -> Dict[str, Any]:
        await asyncio.sleep(0.01)
        return {"symbol": symbol, "price": 182.50, "currency": "USD"}

    @staticmethod
    async def fetch_company_news(symbol: str) -> Dict[str, Any]:
        await asyncio.sleep(0.01)
        return {"symbol": symbol, "headline": f"{symbol} announces record quarterly profits."}

    @staticmethod
    async def calculate_portfolio_value(shares: int, price: float) -> float:
        return shares * price

async def run_parallel_tools(symbol: str):
    print(f"--- 1. Parallel Tool Execution for Symbol: {symbol} ---")
    t1 = ToolSuite.fetch_stock_price(symbol)
    t2 = ToolSuite.fetch_company_news(symbol)
    
    stock_info, news_info = await asyncio.gather(t1, t2)
    print(f"  Parallel Result 1 (Stock): {stock_info}")
    print(f"  Parallel Result 2 (News):  {news_info}")
    return stock_info

async def run_sequential_tools(symbol: str, shares: int):
    print(f"--- 2. Sequential Tool Execution Workflow ---")
    stock_info = await ToolSuite.fetch_stock_price(symbol)
    print(f"  Step 1 Output: Stock Price = ${stock_info['price']}")

    total_val = await ToolSuite.calculate_portfolio_value(shares, stock_info['price'])
    print(f"  Step 2 Output: Portfolio Value ({shares} shares) = ${total_val:,.2f}")

async def main():
    print("=== Module 8: Sequential & Parallel Tool Calling Demo ===")
    await run_parallel_tools("AAPL")
    await run_sequential_tools("AAPL", 50)

if __name__ == "__main__":
    asyncio.run(main())
