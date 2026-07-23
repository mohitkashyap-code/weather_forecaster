@echo off

echo Creating virtual environment...
python -m venv .venv

echo Activating virtual environment...
call .venv\Scripts\activate

echo Upgrading pip...
python -m pip install --upgrade pip

if exist requirements.txt (
    echo Installing dependencies from requirements.txt...
    pip install -r requirements.txt
    echo Setup complete. All dependencies installed.
) else (
    echo requirements.txt not found. Please ensure the file exists in the current directory.
)

echo.
echo Virtual environment is active.
cmd /k
