import asyncio
import httpx


async def fetch_stream():
    timeout = httpx.Timeout(
        connect=10.0,
        read=60.0,   # 👈 THIS IS THE IMPORTANT ONE
        write=10.0,
        pool=10.0,
    )

    async with httpx.AsyncClient(timeout=timeout) as client:
        async with client.stream(
            "POST",
            "http://localhost:8001/stream",
            json={"prompt": "What is weather in NYC? and calculate 243/12"}
        ) as response:
            async for chunk in response.aiter_text():
                print(chunk, end="")


asyncio.run(fetch_stream())
