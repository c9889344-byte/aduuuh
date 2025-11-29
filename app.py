import asyncio
import os
import sys
import threading
import traceback
from contextlib import asynccontextmanager
from datetime import datetime

import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse

bot_running = False
bot_start_time = None
bot_error = None


async def run_bot():
    """Run the Telegram userbot."""
    global bot_running, bot_start_time, bot_error

    try:
        from aiorun import run
        from Zohun import bot
        from Zohun.__main__ import main, stop_main

        bot_start_time = datetime.now()
        bot_running = True
        bot_error = None

        await main()

    except Exception as e:
        bot_error = str(e)
        bot_running = False
        print(f"Bot error: {e}")
        traceback.print_exc()


def start_bot_thread():
    """Start the bot in a separate thread with its own event loop."""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        loop.run_until_complete(run_bot())
    except Exception as e:
        print(f"Bot thread error: {e}")
        traceback.print_exc()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for FastAPI app."""
    global bot_running

    api_id = os.environ.get("API_ID", "0")
    bot_token = os.environ.get("BOT_TOKEN", "")

    if api_id != "0" and bot_token:
        print("Starting Telegram bot in background...")
        bot_thread = threading.Thread(target=start_bot_thread, daemon=True)
        bot_thread.start()
        await asyncio.sleep(2)
    else:
        print("Bot credentials not configured. Set API_ID, API_HASH, and BOT_TOKEN in environment.")
        print("Running in API-only mode.")

    yield

    bot_running = False
    print("Shutting down...")


app = FastAPI(
    title="Zohun Userbot API",
    description="Telegram Userbot with FastAPI keep-alive",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
async def root():
    """Root endpoint - health check."""
    return {
        "status": "running",
        "message": "Zohun Userbot API is active",
        "bot_running": bot_running,
        "uptime": str(datetime.now() - bot_start_time) if bot_start_time else None,
        "error": bot_error
    }


@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring."""
    return JSONResponse(
        status_code=200 if bot_running else 503,
        content={
            "status": "healthy" if bot_running else "degraded",
            "bot_active": bot_running,
            "timestamp": datetime.now().isoformat()
        }
    )


@app.get("/status")
async def bot_status():
    """Get detailed bot status."""
    return {
        "bot_running": bot_running,
        "start_time": bot_start_time.isoformat() if bot_start_time else None,
        "uptime_seconds": (datetime.now() - bot_start_time).total_seconds() if bot_start_time else 0,
        "error": bot_error,
        "environment": {
            "api_id_set": bool(os.environ.get("API_ID", "0") != "0"),
            "api_hash_set": bool(os.environ.get("API_HASH", "")),
            "bot_token_set": bool(os.environ.get("BOT_TOKEN", "")),
            "owner_id_set": bool(os.environ.get("OWNER_ID", "0") != "0")
        }
    }


if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=5000,
        reload=False,
        log_level="info"
    )
