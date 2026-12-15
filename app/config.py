"""Configuration settings for Excel and MySQL."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class DBConfig:
    host: str = os.getenv("MYSQL_HOST", "localhost")
    port: int = int(os.getenv("MYSQL_PORT", "3306"))
    user: str = os.getenv("MYSQL_USER", "root")
    password: str = os.getenv("MYSQL_PASSWORD", "your_mysql_password")
    database: str = os.getenv("MYSQL_DATABASE", "user_directory_db")
    table: str = os.getenv("MYSQL_TABLE", "users")


DEFAULT_EXCEL_PATH = os.getenv("DEFAULT_EXCEL_PATH", "data/users.xlsx")
UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")
