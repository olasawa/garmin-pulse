from backend.app.db import DB_PATH, init_db


def main() -> None:
    tables = init_db()
    print(f"database: {DB_PATH}")
    print("tables: " + ", ".join(tables))


if __name__ == "__main__":
    main()
