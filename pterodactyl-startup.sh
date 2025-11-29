#!/bin/bash

# Pterodactyl Startup Script for Zohun Ubot
# This script prepares and starts the Telegram userbot

set -e

echo "[ZOHUN] Starting deployment..."

# Navigate to working directory
cd /home/container

# Check Python version
echo "[ZOHUN] Checking Python version..."
python --version

# Install dependencies
echo "[ZOHUN] Installing dependencies from requirements.txt..."
pip install -r requirements.txt --quiet --disable-pip-version-check

# Verify critical imports
echo "[ZOHUN] Verifying critical imports..."
python -c "from hydrogram import filters; print('[ZOHUN] ✅ Hydrogram imported successfully')"
python -c "from Zohun.helpers import CMD; print('[ZOHUN] ✅ Zohun helpers imported successfully')"

# Start the bot
echo "[ZOHUN] 🚀 Starting Zohun Ubot with 185 plugins..."
python -m Zohun
