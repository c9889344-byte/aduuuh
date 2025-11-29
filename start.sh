#!/bin/bash

# Find available port for Uvicorn
PORT=$(python -c "import socket; p = next((p for p in range(7860, 7960) if socket.socket().connect_ex(('localhost', p)) != 0), None); print(p)")

# Run Uvicorn in background
uvicorn app:app --host 0.0.0.0 --port $PORT &

UVICORN_PID=$!

# Run the Telegram Userbot
python -m Zohun

# Stop Uvicorn when bot stops
kill $UVICORN_PID
