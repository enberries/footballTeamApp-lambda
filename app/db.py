import os
from typing import Optional
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from sqlalchemy.pool import NullPool

_engine = None
_SessionFactory = None
_scoped = None

def init_engine(db_url: str):
    global _engine, _SessionFactory, _scoped
    if _engine is not None:
        return

    use_null_pool = os.getenv("DB_USE_NULLPOOL", "true").lower() in {"1", "true", "yes", "y"}
    pool_kwargs = dict(pool_pre_ping=True, future=True)

    if use_null_pool:
        pool_kwargs["poolclass"] = NullPool
    else:
        # Respect optional pool sizing if not using NullPool
        pool_kwargs["pool_size"] = int(os.getenv("DB_POOL_SIZE", "3"))
        pool_kwargs["max_overflow"] = int(os.getenv("DB_MAX_OVERFLOW", "5"))

    _engine = create_engine(db_url, **pool_kwargs)
    _SessionFactory = sessionmaker(bind=_engine, expire_on_commit=False, autoflush=False, autocommit=False, future=True)
    _scoped = scoped_session(_SessionFactory)

def session():
    """Get a scoped session (one per Lambda invocation context)."""
    if _scoped is None:
        raise RuntimeError("Database engine not initialized. Set DATABASE_URL and restart.")
    return _scoped

def remove_scoped_session():
    """Remove/cleanup the scoped session (called on app teardown)."""
    if _scoped is not None:
        _scoped.remove()
