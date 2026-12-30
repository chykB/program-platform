from alembic import context

from app.platform.database import create_database_engine
from app.platform.settings import MigrationSettings


def run_migrations() -> None:
    settings = MigrationSettings.model_validate({})
    if context.is_offline_mode():
        context.configure(
            url=settings.migration_database_url,
            literal_binds=True,
            dialect_opts={"paramstyle": "named"},
        )
        with context.begin_transaction():
            context.run_migrations()
        return

    engine = create_database_engine(settings.migration_database_url, connect_timeout=30)
    try:
        with engine.connect() as connection:
            context.configure(connection=connection)
            with context.begin_transaction():
                context.run_migrations()
    finally:
        engine.dispose()


run_migrations()
