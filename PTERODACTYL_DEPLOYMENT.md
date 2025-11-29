# Deploy Zohun Ubot ke Pterodactyl Panel

## Prerequisites
- Pterodactyl Panel/Daemon sudah install
- Server dengan Python 3.10 available
- Git access untuk clone repository

## Step 1: Setup di Pterodactyl Panel

### Create New Server
1. Login ke Pterodactyl Panel Admin
2. Create New Server
3. Pilih node dengan Python 3.10 support
4. Klik "Continue"

### Configuration
- **Image**: Python 3.10 (atau custom image dengan Python)
- **Startup Command**: `python -m Zohun`
- **Memory**: Min 512MB (recommended 1GB untuk 185 plugins)
- **CPU**: Min 50% (recommended 100%)
- **Disk**: Min 5GB

## Step 2: Setup Environment Variables

Di Pterodactyl Panel, set Startup Variables:

```
API_ID=<your_telegram_api_id>
API_HASH=<your_telegram_api_hash>
BOT_TOKEN=<your_bot_token>
BOT_ID=<your_bot_id>
OWNER_ID=<your_owner_id>
LOG_SELLER=<your_log_channel>
LOG_BACKUP=<your_backup_channel>
API_GEMINI=<gemini_key>
GROQ_API_KEY=<groq_key>
API_BOTCHAX=<botchax_key>
API_MAELYN=<maelyn_key>
MAELYN_API_KEY=<maelyn_api_key>
COOKIE_BING=<bing_cookie>
DOKU_MALL_ID=<doku_mall_id>
DOKU_SHARED_KEY=<doku_shared_key>
```

## Step 3: Install & Deploy

### Via Git Clone
```bash
cd /home/pterodactyl/
git clone <your_repo_url> Zohun
cd Zohun
pip install -r requirements.txt
```

### Via File Upload
1. Download sebagai ZIP dari Replit
2. Upload ke server via SFTP
3. Extract dan install dependencies:
```bash
unzip Zohun.zip
cd Zohun
pip install -r requirements.txt
```

## Step 4: Configure Startup Script

Pterodactyl Startup Command:
```
python -m Zohun
```

Atau buat `pterodactyl-startup.sh`:
```bash
#!/bin/bash
cd /home/container
pip install -r requirements.txt --quiet
python -m Zohun
```

## Step 5: First Run & Testing

1. Start server via Pterodactyl Panel
2. Monitor console untuk see startup logs
3. Test commands di Telegram (.help, .ping)
4. Check plugin loading complete

## Troubleshooting

### Bot tidak jalan
- Check console logs di Panel
- Verify API_ID, API_HASH correct
- Ensure Python 3.10 terinstall: `python --version`

### Missing modules
```bash
pip install -r requirements.txt --force-reinstall
```

### Database errors
- Bot auto-create SQLite database
- Ensure disk space available
- Check folder permissions (should be 755)

### Memory issues
Jika bot crash dengan OOM:
- Increase server memory di Panel
- Reduce plugin load (edit __init__.py)
- Monitor dengan: `ps aux | grep python`

## Maintenance

### Update Bot
```bash
git pull origin main
pip install -r requirements.txt
# Restart via Panel
```

### Backup Database
```bash
cp storage/session.db backup/session.db.backup
```

### Monitor Performance
```bash
# SSH ke server
top -p $(pgrep -f "python -m Zohun")
```

## Production Best Practices

1. **Use strong passwords** untuk database
2. **Enable firewall** - hanya allow port yang diperlukan
3. **Backup regularly** - session files & database
4. **Monitor logs** - check untuk errors/warnings
5. **Update dependencies** - security patches
6. **Use systemd** - auto-restart jika crash (optional)

## Support

Jika ada issues:
1. Check `/home/container/logs/` (jika tersedia)
2. Verify environment variables
3. Restart server via Pterodactyl Panel
4. Contact panel administrator

---
**Last Updated**: Nov 28, 2025
**Python Version**: 3.10
**Total Plugins**: 185
