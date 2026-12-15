"""Step 4: Web front page to upload an Excel file and store its data in MySQL."""

from pathlib import Path
from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename
from app.config import DBConfig, UPLOAD_FOLDER
from app.excel_handler import read_users_from_excel
from app.mysql_handler import insert_users_to_mysql

app = Flask(__name__)
app.secret_key = "change-this-secret-key-in-production"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {".xlsx"}


def allowed_file(filename: str) -> bool:
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if "excel_file" not in request.files:
            flash("No file part found in the request.", "error")
            return redirect(url_for("index"))

        file = request.files["excel_file"]
        if not file or file.filename == "":
            flash("Please select an Excel (.xlsx) file to upload.", "error")
            return redirect(url_for("index"))

        if not allowed_file(file.filename):
            flash("Only .xlsx Excel files are supported.", "error")
            return redirect(url_for("index"))

        upload_dir = Path(app.config["UPLOAD_FOLDER"])
        upload_dir.mkdir(parents=True, exist_ok=True)
        safe_name = secure_filename(file.filename)
        saved_path = upload_dir / safe_name
        file.save(saved_path)

        try:
            records = read_users_from_excel(saved_path)
            inserted_count = insert_users_to_mysql(records, DBConfig())
            flash(
                f"Uploaded '{safe_name}' and stored {inserted_count} user record(s) in MySQL!",
                "success",
            )
        except Exception as exc:
            flash(f"Failed to process Excel file: {exc}", "error")

        return redirect(url_for("index"))

    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
