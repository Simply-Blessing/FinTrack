#!/bin/bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install flask
echo "Starting FinTrack v2 on http://127.0.0.1:5000"
python app.py
