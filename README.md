Mini Project - PySide6 GUI

This is a sample PySide6 application scaffold satisfying the mini-project requirements:
- GUI built with PySide6
- SQLite persistence (CRUD)
- External QSS styling loaded from `styles/style.qss`
- Separation of Concerns: models, controllers, views

Run instructions (Windows PowerShell):

1. Create and activate a virtual environment (optional but recommended):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the app:

```powershell
python src\main.py
```

What's included:
- `src/main.py` - application entrypoint
- `src/models` - database and model code
- `src/controllers` - controller connecting models and views
- `src/views` - PySide6 UI
- `styles/style.qss` - external stylesheet

Notes:
- Implemented as a minimal, clear example you can extend for the final submission.
