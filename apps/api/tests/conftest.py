"""Database di prova per i test che hanno bisogno di Postgres.

Usa un database separato (`campione_test`) sullo stesso server di DATABASE_URL, oppure
TEST_DATABASE_URL se c'è. In locale, se Postgres è spento, quei test vengono saltati con il
motivo scritto; nella CI (variabile CI impostata) invece falliscono, così non spariscono.
"""

import os
from collections.abc import Iterator
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import Engine, create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import OperationalError

from config import get_settings, normalize_database_url

API_DIR = Path(__file__).resolve().parent.parent
TEST_DATABASE_NAME = "campione_test"


def _test_database_url() -> str:
    explicit = os.environ.get("TEST_DATABASE_URL")
    if explicit:
        return normalize_database_url(explicit)
    base = make_url(get_settings().sqlalchemy_url)
    return base.set(database=TEST_DATABASE_NAME).render_as_string(hide_password=False)


def _recreate_database(url: str) -> None:
    """Drop and create the test database, connecting to the server's default database."""
    target = make_url(url)
    admin = create_engine(target.set(database="postgres"), isolation_level="AUTOCOMMIT")
    with admin.connect() as connection:
        connection.execute(text(f'DROP DATABASE IF EXISTS "{target.database}" WITH (FORCE)'))
        connection.execute(text(f'CREATE DATABASE "{target.database}"'))
    admin.dispose()


@pytest.fixture(scope="session")
def database_url() -> str:
    url = _test_database_url()
    try:
        _recreate_database(url)
    except OperationalError as error:
        if os.environ.get("CI"):
            raise
        pytest.skip(
            f"Postgres non raggiungibile ({error.__class__.__name__}): docker compose up -d"
        )
    return url


@pytest.fixture
def alembic_config(database_url: str) -> Config:
    config = Config(str(API_DIR / "alembic.ini"))
    config.set_main_option("sqlalchemy.url", database_url.replace("%", "%%"))
    return config


@pytest.fixture
def engine(alembic_config: Config, database_url: str) -> Iterator[Engine]:
    """An engine on a database migrated to the latest revision."""
    command.upgrade(alembic_config, "head")
    engine = create_engine(database_url)
    yield engine
    engine.dispose()
