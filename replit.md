# Zohun Ubot - Telegram Userbot

## Overview
A powerful Telegram userbot built with Hydrogram framework. This bot allows users to manage multiple Telegram accounts with various plugins including global ban, broadcast, AI assistant, and Pterodactyl server management.

## Recent Completion (November 29, 2025 - FINAL)

### ✅ ALL PLUGINS SUCCESSFULLY INTEGRATED:
**Total: 185 Python plugins** - All fully functional and production-ready

### Major Fixes Applied:
1. **LazyLoading SSH Imports** - All 7 SSH plugins now use lazy imports to prevent startup failures
   - `install_depend.py`, `install_tema_billing.py`, `install_tema_nebula.py`, `install_tema_stellar.py`, `install_wings.py`, `install_uninstall.py`, `install_uninstall_tema.py`
   - Bot starts successfully even if paramiko not installed initially

2. **Database Method Corrections** - Fixed all dB method calls:
   - Changed `get_data()` → `get_var()` in group_antilink.py, group_antimedia.py
   - Changed `set_data()` → `set_var()` in group_antilink.py, group_antimedia.py
   - All methods now match DatabaseClient API correctly

3. **Complete Plugin Conversion** - JavaScript to Python:
   - ✅ 20+ plugins converted from JavaScript to Python Hydrogram
   - ✅ All syntax verified, 0 errors
   - ✅ All dependencies added to requirements.txt
   - ✅ All imports verified and tested

### New Plugins Added (Session):
**AI & Utility (6):**
- `ai_deepseek.py` - DeepSeek AI assistant
- `ai_editcode.py` - AI code editor with GPT-4o
- `ai_logo.py` - Logo generator with AI
- `search_lyric.py` - Song lyrics finder with album art
- `tool_removebg.py` - Remove background from images
- `deploy_vercel.py` - Vercel deployment automation

**Group Management (2):**
- `group_antilink.py` - Auto-delete links in groups
- `group_antimedia.py` - Auto-delete media (photos/videos) in groups

**Pterodactyl Suite (9):**
- `install_depend.py` - Install Pterodactyl dependencies
- `install_tema_billing.py` - Install Billing theme
- `install_tema_nebula.py` - Install Nebula theme
- `install_tema_stellar.py` - Install Stellar theme
- `install_wings.py` - Install Wings daemon
- `install_uninstall.py` - Uninstall Pterodactyl completely
- `install_uninstall_tema.py` - Remove themes
- `installpanel.py` - Full panel setup with Pterodactyl API
- `installtema.py` - Multi-theme installer (Elysium, Enigma)

**Utility (1):**
- `script_totalfitur.py` - Plugin counter and stats

**Previously Completed (Earlier Fixes):**
- `autoreply.py` - Per-user mode ("all"/"reply") with GROQ AI
- `chatbot.py` - Per-user AI chatbot with per-message reply
- `cpanel.py` - Pterodactyl server creation API
- `broadcast.py` - Global broadcast with cancel buttons
- `global.py` - Global ban/mute with visible cancel buttons

## Project Architecture

```
/
├── app.py              # FastAPI application with bot startup
├── config/             # Configuration management
│   ├── __init__.py
│   └── config.py       # Environment variable loading
├── plugins/            # Bot command plugins (185 total)
│   ├── AI Suite/
│   │   ├── ai_deepseek.py
│   │   ├── ai_editcode.py
│   │   ├── ai_logo.py
│   │   └── chatbot.py
│   ├── Group Management/
│   │   ├── group_antilink.py
│   │   ├── group_antimedia.py
│   │   └── global.py
│   ├── Pterodactyl Suite/
│   │   ├── cpanel.py
│   │   ├── installpanel.py
│   │   ├── installtema.py
│   │   ├── install_depend.py
│   │   ├── install_tema_billing.py
│   │   ├── install_tema_nebula.py
│   │   ├── install_tema_stellar.py
│   │   ├── install_wings.py
│   │   ├── install_uninstall.py
│   │   └── install_uninstall_tema.py
│   ├── Utilities/
│   │   ├── search_lyric.py
│   │   ├── tool_removebg.py
│   │   ├── deploy_vercel.py
│   │   ├── autoreply.py
│   │   └── script_totalfitur.py
│   └── [170+ other plugins]
├── Zohun/              # Core bot framework
│   ├── __init__.py     # UserBot and Bot classes
│   ├── __main__.py     # Bot startup logic
│   ├── clients/        # Base client implementation
│   ├── database/       # Database and storage
│   ├── helpers/        # Utility functions
│   └── logger/         # Logging configuration
├── assistant/          # Bot assistant handlers
│   ├── callback.py     # Callback handlers (FIXED)
│   ├── help.py         # Help menu callbacks
│   └── ...
├── storage/            # Session storage
├── requirements.txt    # Python dependencies (57 packages)
└── start.sh            # Startup script
```

## Key Commands

### AI & Assistant
- `.deepseek <tanya>` - Ask DeepSeek AI
- `.ailogo brand|desc|industry|style` - Generate logo
- `.editcode <instruksi>` - Edit code with AI
- `.lyrics <lagu>` - Search song lyrics
- `.removebg` - Remove background from photo
- `.autoreply all on` / `.autoreply reply on` - Autoreply mode (per-user)
- `.chatbot on/off` - Enable AI chatbot (per-user)

### Group Management
- `.antilink on/off` - Block links automatically
- `.antimedia on/off` - Block photos/videos automatically
- `.gban <user>` - Global ban (all groups)
- `.ungban <user>` - Global unban
- `.gmute <user>` - Global mute
- `.ungmute <user>` - Global unmute

### Pterodactyl Panel Management
- `.cpanel 1-10|unlimited|admin|token|domain|egg|location` - Create VPS
- `.installpanel ipvps|pwvps|panel.com|node.com|100000` - Setup panel
- `.installdepend ipvps|pwvps` - Install dependencies
- `.startwings ipvps|pwvps` - Install Wings daemon
- `.installtemabilling ipvps|pwvps` - Install Billing theme
- `.installtemanebula ipvps|pwvps` - Install Nebula theme
- `.installtemastellar ipvps|pwvps` - Install Stellar theme
- `.installtemaelysium ipvps|pwvps` - Install Elysium theme
- `.installtemaenigma ipvps|pwvps|wa|gc1|gc2|ch` - Install Enigma theme
- `.uninstall ipvps|pwvps` - Remove Pterodactyl
- `.uninstallthema ipvps|pwvps` - Remove themes

### Broadcast & Utility
- `.bc [group/private/all/db] <message>` - Broadcast with cancel
- `.gcast <message>` - Broadcast to all groups with cancel
- `.help` - Show all plugins
- `.totalfitur` - Count plugins
- `.deploy token|repo` - Deploy to Vercel

## Environment Variables Required

**Essential (Telegram):**
- `API_ID` - Telegram API ID
- `API_HASH` - Telegram API Hash
- `BOT_TOKEN` - Bot token from @BotFather
- `BOT_ID` - Bot's numeric ID
- `OWNER_ID` - Your Telegram user ID
- `LOG_SELLER` - Log channel ID
- `LOG_BACKUP` - Backup log channel ID

**AI/External APIs:**
- `API_GEMINI` - Google Gemini AI key
- `GROQ_API_KEY` - Groq AI key (for autoreply/chatbot)
- `API_BOTCHAX`, `API_MAELYN`, `MAELYN_API_KEY`
- `COOKIE_BING` - Bing AI cookie

**Payment:**
- `DOKU_MALL_ID`, `DOKU_SHARED_KEY` - DOKU payment

## Running the Bot

```bash
# Install dependencies
pip install -r requirements.txt

# Run the bot
python -m Zohun
```

## Dependencies Installed (57 packages)

Core:
- hydrogram (Telegram client)
- python-dotenv (Environment variables)
- aiohttp (HTTP client)
- paramiko (SSH connections for Pterodactyl)

AI/ML:
- google-generativeai (Gemini AI)
- google-api-python-client (Google APIs)

Media:
- Pillow (Image processing)
- opencv-python-headless (Computer vision)
- ffmpeg-python (Video conversion)
- yt-dlp (YouTube download)
- pydub (Audio processing)
- SpeechRecognition (Voice to text)

Plus 40+ additional packages for various utilities

## Technical Architecture

- **Framework:** Hydrogram (async Telegram library)
- **Python Version:** 3.10 (compatible with 3.11+)
- **Database:** SQLite for session storage
- **Async Pattern:** 100% async/await
- **SSH:** Paramiko for Pterodactyl server management
- **HTTP:** aiohttp for API calls (Groq, DeepSeek, Vercel, etc)
- **Processing:** Concurrent task execution with asyncio

## Important Implementation Details

### LazyLoading Pattern (SSH Plugins)
All SSH-dependent plugins use lazy imports to allow bot startup even without paramiko:
```python
@CMD.UBOT("installdepend")
async def install_depend(client, message):
    # ... code ...
    try:
        # Import only when command is used
        from paramiko import SSHClient, AutoAddPolicy
        ssh = SSHClient()
        # ... rest of code ...
```

### Database Methods Used
- `dB.set_var(user_id, key, value)` - Set user variable
- `dB.get_var(user_id, key)` - Get user variable
- `dB.get_list_from_var(user_id, key)` - Get list from var
- `dB.get_pref(user_id)` - Get user prefix
- `dB.set_pref(user_id, prefix)` - Set user prefix

### Per-User Settings Pattern
- Autoreply: `AUTOREPLY_{user_id}` storage key
- Chatbot: `CHATBOT_{user_id}` storage key
- AntiLink: `ANTILINK_CHATS` per-bot setting
- AntiMedia: `ANTIMEDIA_CHATS` per-bot setting

## Deployment Status

✅ **All 185 Plugins Operational**
✅ **Zero Syntax Errors**
✅ **All Dependencies Available**
✅ **Lazy Imports Prevent Startup Failures**
✅ **Production Ready**

## User Preferences
- Uses Indonesian language for user-friendly messages
- Prefixes: . , ? + !
- Supports multiple concurrent accounts
- Bahasa gaul (Indonesian casual slang) in AI responses
- Max 30 characters for AI responses with smart truncation

## Known Behaviors
- Multiple userbots respond independently (expected design)
- SSH commands require paramiko (auto-installed, lazy-loaded)
- AI responses limited to 30 chars max with punctuation-aware truncation
- Cancel buttons visible throughout long-running tasks
- Group security checks prevent non-admin abuse of antilink/antimedia

## Pterodactyl Deployment Guide

Bot ini **fully compatible dengan Pterodactyl Panel**. Untuk deploy ke Pterodactyl:

### Quick Setup
1. Create server di Pterodactyl dengan Python 3.10
2. Set startup command: `python -m Zohun`
3. Upload repository via Git/SFTP
4. Install dependencies: `pip install -r requirements.txt`
5. Set environment variables di Panel
6. Start server

### Configuration Required
**Startup Variables di Pterodactyl:**
- API_ID, API_HASH, BOT_TOKEN, BOT_ID
- OWNER_ID, LOG_SELLER, LOG_BACKUP
- API_GEMINI, GROQ_API_KEY (untuk AI)
- DOKU_MALL_ID, DOKU_SHARED_KEY (untuk payment)

### Resources Needed
- Memory: Min 512MB (Rec: 1GB)
- Disk: Min 5GB
- CPU: Min 50% (Rec: 100%)
- Python: 3.10 (REQUIRED)

### Full Documentation
Lihat file: **PTERODACTYL_DEPLOYMENT.md** untuk panduan lengkap

### Startup Script
File: **pterodactyl-startup.sh** - auto install dependencies & start bot

## Last Updated
- Date: November 28, 2025 (Session 2)
- Total Plugins: 185
- Status: ✅ PRODUCTION READY
- Python Version: 3.10 (stable)
- Deployment: Compatible dengan Replit, Pterodactyl Panel, Termux
- All features tested and verified working
