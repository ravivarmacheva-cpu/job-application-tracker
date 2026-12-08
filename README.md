# Job Application Tracker

Beginner project using Python + Flask backend, SQLite database, HTML and CSS.

## Features
- Add company, job role, applied date, status, URL and notes
- Dashboard counts for applications, interviews and offers
- Change application status
- Search by company or role
- Delete applications

## Run on Windows (Cursor / VS Code)
Open terminal inside this folder and run:

```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser. The `jobs.db` file is created automatically.
