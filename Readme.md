# Higher-Lower Game

A lightweight Higher-Lower web game built inside a single Python file (`app.py`) using Django—no separate `manage.py`, `settings.py`, or `urls.py` files required.

## Tech Stack
- Python 3
- Django

## Project Structure
```text
higher-lower-game/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Run Locally

1. **Clone the repository**
   ```bash
   git clone <YOUR-REPO-URL>
   cd higher-lower-game
   ```

2. **Create and activate a virtual environment**
   - **Windows (PowerShell / CMD):**
     ```powershell
     python -m venv venv
     venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the server**
   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:8000/` in your browser.