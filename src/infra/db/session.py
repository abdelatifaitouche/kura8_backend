from src.infra.db.engine import engine
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker


SessionLocal = async_sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=True,
    echo=True,
)


def get_db():
    session: AsyncSession = SessionLocal()
    try:
        yield session
    except:
        raise
