#!/bin/bash

echo "Creating virtual environment..."
python -m venv .venv

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Upgrading pip..."
python -m pip install --upgrade pip

if [ -f "requirements.txt" ]; then
    echo "Installing dependencies from requirements.txt..."
    pip install -r requirements.txt
    echo "Setup complete. All dependencies installed."
else
    echo "requirements.txt not found. Please ensure the file exists in the current directory."
fi

echo ""
echo "Virtual environment is active."
$SHELL
