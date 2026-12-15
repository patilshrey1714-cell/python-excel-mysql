"""CLI runner for creating/storing Excel records and syncing them to MySQL."""

import argparse
from app.config import DBConfig, DEFAULT_EXCEL_PATH
from app.excel_handler import create_or_append_user, read_users_from_excel
from app.mysql_handler import insert_users_to_mysql


def prompt_and_save_excel(excel_path: str) -> None:
    print("=== Enter User Details ===")
    user_name = input("User Name: ").strip()
    age = int(input("Age: ").strip())
    phone_number = input("Phone Number: ").strip()
    address = input("Address: ").strip()

    saved_path = create_or_append_user(
        excel_path=excel_path,
        user_name=user_name,
        age=age,
        phone_number=phone_number,
        address=address,
    )
    print(f"Saved user record to {saved_path}")


def sync_excel_to_mysql(excel_path: str) -> None:
    records = read_users_from_excel(excel_path)
    config = DBConfig()
    count = insert_users_to_mysql(records, config)
    print(f"Inserted {count} record(s) from '{excel_path}' into MySQL table '{config.table}'.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Excel <-> MySQL User Data CLI")
    parser.add_argument(
        "--mode",
        choices=["add", "sync", "both"],
        default="both",
        help="add: prompt & save to Excel | sync: read Excel & insert to MySQL | both: do both",
    )
    parser.add_argument(
        "--excel",
        default=DEFAULT_EXCEL_PATH,
        help="Path to the .xlsx file",
    )
    args = parser.parse_args()

    if args.mode in ("add", "both"):
        prompt_and_save_excel(args.excel)
    if args.mode in ("sync", "both"):
        sync_excel_to_mysql(args.excel)


if __name__ == "__main__":
    main()
