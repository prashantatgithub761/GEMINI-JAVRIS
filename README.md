# Virtual Event AI Assistant (Python)

A complete, local-first project for an AI-style assistant that helps visitors discover and navigate events at large venues (e.g., Pragati Maidan).

## What’s inside
- **Backend (FastAPI + SQLite)**: Events CRUD, chat endpoint, conversation storage.
- **Frontend (HTML + JS)**: Browser UI to browse events and chat with the assistant.
- **Voice Client (Python)**: Microphone-based interaction using SpeechRecognition + pyttsx3.
- **CLI Client (Python)**: Terminal chat that also stores conversations.
- **Data**: Seed events JSON.

## Quickstart
1) Create a virtual environment (recommended)
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

2) Install dependencies
```bash
pip install -r requirements.txt
```

3) Initialize the database and run server
```bash
# from project root
uvicorn backend.app:app --reload
```

4) Open the web UI
- Go to: http://127.0.0.1:8000  (FastAPI serves the static frontend)

## Voice client (optional)
In a second terminal:
```bash
python voice/voice_assistant.py
```
Speak your query. Say *"exit"* to quit.

## CLI client (optional)
```bash
python cli/assistant_cli.py
```

## Environment variables
Copy `.env.example` to `.env` (optional). All values have safe defaults:
```
OPENAI_API_KEY=
DATABASE_URL=sqlite:///./assistant.db
```

> This project does **not** require external LLMs by default; it uses simple rule-based + fuzzy matching.
> If you add an API key and modify `backend/nlp.py`, you can plug in a hosted model.

---

## Folder Structure
```
virtual-event-assistant/
├─ backend/
│  ├─ app.py
│  ├─ db.py
│  ├─ models.py
│  ├─ schemas.py
│  ├─ crud.py
│  ├─ nlp.py
│  ├─ router_events.py
│  └─ router_chat.py
├─ frontend/
│  ├─ index.html
│  ├─ static/
│  │  ├─ app.js
│  │  └─ style.css
├─ voice/
│  └─ voice_assistant.py
├─ cli/
│  └─ assistant_cli.py
├─ data/
│  └─ seed_events.json
├─ requirements.txt
├─ .env.example
└─ README.md
```

## Notes
- All conversations are stored in `assistant.db` (SQLite).
- CORS is enabled for local development.
- The assistant can list events, search by name/category/time, and provide directions (hall hints) based on stored data.
