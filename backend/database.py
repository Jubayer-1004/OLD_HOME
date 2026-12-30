import os

from sqlalchemy import URL, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import declarative_base, sessionmaker


def _get_database_url():
    database_url = os.getenv("DATABASE_URL", "").strip()
    if database_url:
        if database_url.startswith("mysql://"):
            database_url = database_url.replace("mysql://", "mysql+pymysql://", 1)
        return database_url

    port_value = os.getenv("DB_PORT", os.getenv("MYSQL_PORT", "3306"))
    try:
        port = int(port_value)
    except ValueError as exc:
        raise RuntimeError("DB_PORT must be an integer.") from exc

    return URL.create(
        "mysql+pymysql",
        username=os.getenv("DB_USER", os.getenv("MYSQL_USER", "root")),
        password=os.getenv("DB_PASSWORD", os.getenv("MYSQL_PASSWORD", "")),
        host=os.getenv("DB_HOST", os.getenv("MYSQL_HOST", "127.0.0.1")),
        port=port,
        database=os.getenv("DB_NAME", os.getenv("MYSQL_DB", "old_home_db")),
        query={"charset": "utf8mb4"},
    )


DATABASE_URL = _get_database_url()
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def check_database_connection() -> None:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        raise RuntimeError(
            "Unable to connect to the configured database. Check DATABASE_URL or "
            "DB_HOST, DB_PORT, DB_NAME, DB_USER, and DB_PASSWORD."
        ) from exc


check_database_connection()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
