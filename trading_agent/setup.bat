@echo off
echo Setting up trading agent venv...
cd /d "%~dp0"
if not exist venv (
  python -m venv venv
  echo Venv created.
)
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
echo Setup complete. Run 'call venv\Scripts\activate.bat' then 'python main.py --help'
pause

