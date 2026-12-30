from sqlalchemy import Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError


def create_database_engine(database_url: str, *, connect_timeout: int = 3) -> Engine:
    return create_engine(
        database_url,
        connect_args={"connect_timeout": connect_timeout},
        hide_parameters=True,
        pool_pre_ping=True,
    )


def database_is_ready(engine: Engine) -> bool:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return False
    return True
