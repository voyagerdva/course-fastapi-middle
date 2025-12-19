import asyncio

async def main():
    loop = asyncio.get_running_loop()
    print("before:", loop._default_executor)

    await asyncio.to_thread(sum, [1, 2, 3])

    print("after:", loop._default_executor)

asyncio.run(main())