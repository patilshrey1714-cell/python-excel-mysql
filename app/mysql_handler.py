"""Step 3: Connect to MySQL, ensure database/table exist, and insert user records."""

from typing import Dict, Iterable, Union
import mysql.connector
from app.config import DBConfig


def _connect(config: DBConfig, include_db: bool = True):
    kwargs = {
        "host": config.host,
        "port": config.port,
        "user": config.user,
        "password": config.password,
    }
    if include_db:
        kwargs["database"] = config.database
    return mysql.connector.connect(**kwargs)


def init_database_and_table(config: DBConfig) -> None:
    """Create the target database and users table if they do not exist."""
    conn = _connect(config, include_db=False)
    try:
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{config.database}`")
        conn.commit()
        cursor.close()
    finally:
        conn.close()

    conn = _connect(config, include_db=True)
    try:
        cursor = conn.cursor()
        cursor.execute(f"""
            CREATE TABLE IF NOT EXISTS `{config.table}` (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_name VARCHAR(150) NOT NULL,
                age INT NOT NULL,
                phone_number VARCHAR(30) NOT NULL,
                address TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        cursor.close()
    finally:
        conn.close()


def insert_users_to_mysql(
    users: Iterable[Dict[str, Union[str, int]]],
    config: DBConfig,
) -> int:
    """Insert user records into MySQL and return the number of rows inserted."""
    init_database_and_table(config)
    user_list = list(users)
    if not user_list:
        return 0

    sql = f"""
        INSERT INTO `{config.table}` (user_name, age, phone_number, address)
        VALUES (%s, %s, %s, %s)
    """
    values = [
        (u["user_name"], int(u["age"]), str(u["phone_number"]), str(u["address"]))
        for u in user_list
    ]

    conn = _connect(config, include_db=True)
    try:
        cursor = conn.cursor()
        cursor.executemany(sql, values)
        conn.commit()
        inserted = cursor.rowcount
        cursor.close()
        return inserted
    finally:
        conn.close()
