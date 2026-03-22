import argparse
from pathlib import Path

from sqlalchemy import create_engine

from app.core.config import get_settings


def apply_sql_file(path: Path) -> None:
    settings = get_settings()
    engine = create_engine(settings.database_url, pool_pre_ping=True)
    raw_connection = engine.raw_connection()

    try:
        cursor = raw_connection.cursor()
        try:
            cursor.execute(path.read_text(encoding="utf-8"))
        finally:
            cursor.close()
        raw_connection.commit()
    finally:
        raw_connection.close()
        engine.dispose()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Apply SQL files to the configured DB."
    )
    parser.add_argument("paths", nargs="+", help="One or more SQL files to execute.")
    args = parser.parse_args()

    for raw_path in args.paths:
        apply_sql_file(Path(raw_path).resolve())


if __name__ == "__main__":
    main()
