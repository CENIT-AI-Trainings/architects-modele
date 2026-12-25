# ============================================================
# CENIT AI ARCHITECTS - Session 25 - THE APP WITH A SILENT AI (ready to use)
# Your app, but the AI never answers. Free: no AI call. Open it with:
#     python -m streamlit run broken_app.py
# ============================================================

import runpy
from pathlib import Path

import ai_part
import connection

ai_part.REAL_AI = True
connection.has_key = lambda: True
connection.can_call = lambda: True
connection.ask_ai = lambda messages: None
runpy.run_path(str(Path(__file__).resolve().parent / "app.py"), run_name="__main__")
