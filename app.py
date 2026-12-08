from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "replace-this-key"
DB = Path(__file__).with_name("jobs.db")

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL, role TEXT NOT NULL, status TEXT NOT NULL,
            applied_date TEXT NOT NULL, job_url TEXT, notes TEXT)""")

@app.route("/")
def home():
    with db() as con:
        jobs = con.execute("SELECT * FROM jobs ORDER BY applied_date DESC, id DESC").fetchall()
        total = con.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
        interviews = con.execute("SELECT COUNT(*) FROM jobs WHERE status='Interview'").fetchone()[0]
        offers = con.execute("SELECT COUNT(*) FROM jobs WHERE status='Offer'").fetchone()[0]
    return render_template("index.html", jobs=jobs, total=total, interviews=interviews, offers=offers)

@app.post("/add")
def add():
    company, role, date = (request.form.get(k, "").strip() for k in ("company", "role", "applied_date"))
    if not company or not role or not date:
        flash("Please fill in company, role and date.")
        return redirect(url_for("home"))
    with db() as con:
        con.execute("INSERT INTO jobs(company,role,status,applied_date,job_url,notes) VALUES(?,?,?,?,?,?)",
            (company, role, request.form.get("status","Applied"), date,
             request.form.get("job_url","").strip(), request.form.get("notes","").strip()))
    flash("Job application saved.")
    return redirect(url_for("home"))

@app.post("/status/<int:job_id>")
def status(job_id):
    with db() as con:
        con.execute("UPDATE jobs SET status=? WHERE id=?", (request.form.get("status","Applied"), job_id))
    return redirect(url_for("home"))

@app.post("/delete/<int:job_id>")
def delete(job_id):
    with db() as con:
        con.execute("DELETE FROM jobs WHERE id=?", (job_id,))
    flash("Application deleted.")
    return redirect(url_for("home"))

@app.get("/search")
def search():
    q = request.args.get("q","").strip()
    with db() as con:
        jobs = con.execute("SELECT * FROM jobs WHERE company LIKE ? OR role LIKE ? ORDER BY applied_date DESC",
                           (f"%{q}%",f"%{q}%")).fetchall()
        total = con.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
        interviews = con.execute("SELECT COUNT(*) FROM jobs WHERE status='Interview'").fetchone()[0]
        offers = con.execute("SELECT COUNT(*) FROM jobs WHERE status='Offer'").fetchone()[0]
    return render_template("index.html", jobs=jobs, total=total, interviews=interviews, offers=offers)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
