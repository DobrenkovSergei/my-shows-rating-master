from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import NullPool

from app.settings import settings


class PostgresqlClient:
    sessionmaker: async_sessionmaker[AsyncSession] | None

    def __init__(self) -> None:
        self.sessionmaker = None

    async def init(self, null_poll_class: bool = False):
        self.async_engine = create_async_engine(
            url=str(settings.POSTGRES_DSN),
            echo=False,
            poolclass=NullPool if null_poll_class else None,
        )
        self.sessionmaker = async_sessionmaker(self.async_engine, expire_on_commit=False)

    async def deinit(self):
        await self.async_engine.dispose()

    async def get_session(self):
        if not self.sessionmaker:
            raise Exception('Client not initialized')

        async with self.sessionmaker() as session:
            yield session


postgresql_client = PostgresqlClient()
