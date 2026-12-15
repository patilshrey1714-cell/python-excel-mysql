# Assignment 3: Python Excel to MySQL Application

## Project Structure
```text
Assignment 3 - Python Excel to MySQL Application/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── excel_handler.py
│   └── mysql_handler.py
├── templates/
│   └── index.html
├── cli.py
├── web_app.py
├── requirements.txt
└── README.md
```

## Setup
```bash
pip install -r requirements.txt
export MYSQL_HOST=localhost
export MYSQL_USER=root
export MYSQL_PASSWORD=your_mysql_password
export MYSQL_DATABASE=user_directory_db
```

## Usage
1. **Create/Append Excel & Sync to MySQL via CLI:**
   ```bash
   python cli.py --mode both --excel data/users.xlsx
   ```
2. **Upload Excel via Front Page:**
   ```bash
   python web_app.py
   ```
   Open `http://127.0.0.1:5000` in your browser and upload an `.xlsx` file.
