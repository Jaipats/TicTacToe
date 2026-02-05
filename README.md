# Tic Tac Toe (Streamlit)

A simple two-player Tic Tac Toe game built with Streamlit.

## Requirements

- Python 3.9+
- Git (optional, for cloning)

## Download

Option 1: Clone with Git

```bash
git clone <your-repo-url>
cd TicTacToe
```

Option 2: Download ZIP

- Download the ZIP from GitHub.
- Extract it and open the `TicTacToe` folder.

## Install And Run (macOS)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

If Streamlit does not open automatically, it will print a local URL in the terminal. Open that URL in your browser.

## Install And Run (Windows)

PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Command Prompt

```cmd
py -m venv .venv
.\.venv\Scripts\activate.bat
pip install -r requirements.txt
streamlit run app.py
```

If the terminal shows a local URL, open it in your browser.

## Troubleshooting

If `streamlit` is not found, make sure the virtual environment is activated and run:

```bash
pip install -r requirements.txt
```

If you are on Windows and activation is blocked in PowerShell, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Then activate the environment again.

## Project Structure

- `app.py` Streamlit app
- `requirements.txt` Python dependencies
