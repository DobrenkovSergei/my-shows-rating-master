import asyncio

from sqlalchemy import text

from app.postgresql.client import postgresql_client


async def main():
    await postgresql_client.init()

    while True:
        try:
            async for session in postgresql_client.get_session():
                await session.execute(text('SELECT 1'))
                print("Database ready")
                return

        except ConnectionRefusedError:
            await asyncio.sleep(1)


asyncio.run(main())
