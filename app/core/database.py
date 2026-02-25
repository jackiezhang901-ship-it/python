"""
Database configuration and session management with connection pool
"""
from sqlalchemy import create_engine, pool
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from ..config.settings import get_settings

settings = get_settings()

# Create SQLAlchemy engine with connection pool
if "sqlite" in settings.DATABASE_URL:
    # SQLite doesn't support connection pool
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False},
        echo=settings.DEBUG,
        poolclass=pool.StaticPool,
        connect_args={
            "check_same_thread": False,
            "timeout": settings.DB_POOL_TIMEOUT
        }
    )
else:
    # PostgreSQL, MySQL, etc. use connection pool
    engine = create_engine(
        settings.DATABASE_URL,
        echo=settings.DEBUG,
        pool_size=settings.DB_POOL_SIZE,
        max_overflow=settings.DB_MAX_OVERFLOW,
        pool_timeout=settings.DB_POOL_TIMEOUT,
        pool_recycle=settings.DB_POOL_RECYCLE,
        pool_pre_ping=settings.DB_POOL_PRE_PING,
        poolclass=pool.QueuePool
    )

# Create SessionLocal class with scoped session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

# Create Base class for models
Base = declarative_base()


def get_db():
    """
    Dependency function that yields database sessions
    Uses connection pool for better performance
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize database tables
    """
    Base.metadata.create_all(bind=engine)


def close_db():
    """
    Close all database connections
    """
    engine.dispose()
