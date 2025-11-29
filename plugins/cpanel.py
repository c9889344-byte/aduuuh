import asyncio
import aiohttp
import os
from hydrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from Zohun.database import dB
from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "Cpanel"
__HELP__ = """<blockquote>Create Server Pterodactyl Panel</blockquote>

<blockquote>**Create Server dengan Pilihan GB**</blockquote>
    **Create server 1-10GB, Unlimited, atau Admin Panel**
        `{0}1gb` (namapanel,idtele)
        `{0}2gb` (namapanel,idtele)
        ... up to `{0}10gb`
        `{0}unli` (namapanel,idtele) - Unlimited resources
        `{0}admin` (namapanel,idtele) - Admin Panel Account

<blockquote>**Set Cpanel Configuration**</blockquote>
    **Atur konfigurasi panel pterodactyl**
        `{0}setcpanel` (domain|plta|pltc|egg|loc|log_channel)

<b>   {1}</b>
"""

async def load_config(client):
    """Load config dari database"""
    try:
        config_data = await dB.get_var(client.me.id, "CPANEL_CONFIG")
        if config_data:
            return config_data
    except Exception as e:
        logger.error(f"Error loading cpanel config: {e}")
    return None

def get_server_specs(server_type):
    """Get server specifications berdasarkan tipe"""
    specs = {
        "1gb": {"memory": 1024, "disk": 1024, "cpu": 30, "db": 1, "backups": 3},
        "2gb": {"memory": 2048, "disk": 2048, "cpu": 60, "db": 2, "backups": 5},
        "3gb": {"memory": 3072, "disk": 3072, "cpu": 90, "db": 3, "backups": 5},
        "4gb": {"memory": 4096, "disk": 4096, "cpu": 120, "db": 4, "backups": 10},
        "5gb": {"memory": 5120, "disk": 5120, "cpu": 150, "db": 5, "backups": 10},
        "6gb": {"memory": 6144, "disk": 6144, "cpu": 180, "db": 6, "backups": 15},
        "7gb": {"memory": 7168, "disk": 7168, "cpu": 210, "db": 7, "backups": 15},
        "8gb": {"memory": 8192, "disk": 8192, "cpu": 240, "db": 8, "backups": 20},
        "9gb": {"memory": 9216, "disk": 9216, "cpu": 270, "db": 9, "backups": 20},
        "10gb": {"memory": 10240, "disk": 10240, "cpu": 300, "db": 10, "backups": 25},
        "unli": {"memory": 102400, "disk": 102400, "cpu": 999, "db": 100, "backups": 100},
        "admin": {"memory": 102400, "disk": 102400, "cpu": 999, "db": 100, "backups": 100, "admin": True}
    }
    return specs.get(server_type)

async def create_ptero_server(session, config, username, target_id, server_type, em):
    """Create server di Pterodactyl Panel - REAL API CALL"""
    try:
        domain = config.get("domain")
        plta = config.get("plta")
        egg = config.get("egg", "1")
        loc = config.get("loc", "1")
        
        specs = get_server_specs(server_type)
        if not specs:
            return None, f"{em.gagal}<b>Tipe server tidak valid</b>"
        
        name = f"{username}-{server_type}"
        email = f"{username}@panel.local"
        password = f"{username}#{''.join([str(i) for i in range(1, 5)])}"
        
        headers = {
            "Authorization": f"Bearer {plta}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        # 1. CREATE USER via Pterodactyl API
        user_payload = {
            "email": email,
            "username": username,
            "first_name": username,
            "last_name": server_type,
            "language": "en",
            "password": password
        }
        
        logger.info(f"Creating user: {username} on {domain}")
        async with session.post(
            f"{domain}/api/application/users",
            json=user_payload,
            headers=headers,
            ssl=False,
            timeout=aiohttp.ClientTimeout(total=30)
        ) as resp:
            if resp.status != 201:
                error_data = await resp.json()
                error_msg = error_data.get("errors", [{}])[0].get("detail", f"HTTP {resp.status}")
                logger.error(f"User creation failed: {error_msg}")
                return None, f"{em.gagal}<b>User creation failed: {error_msg}</b>"
            
            user_data = await resp.json()
            user_id = user_data["attributes"]["id"]
            logger.info(f"User created with ID: {user_id}")
        
        # 2. CREATE SERVER via Pterodactyl API
        is_admin = specs.get("admin", False)
        
        server_payload = {
            "name": name,
            "description": f"Server untuk {username} ({server_type.upper()})",
            "user": user_id,
            "egg": int(egg),
            "docker_image": "ghcr.io/parkervcp/yolks:nodejs_18",
            "startup": "npm start",
            "environment": {
                "INST": "npm",
                "USER_UPLOAD": "1",
                "AUTO_UPDATE": "0",
                "CMD_RUN": "npm start"
            },
            "limits": {
                "memory": specs["memory"],
                "swap": 0,
                "disk": specs["disk"],
                "io": 500,
                "cpu": specs["cpu"]
            },
            "feature_limits": {
                "databases": specs["db"],
                "allocations": 5,
                "backups": specs["backups"],
                "cpu_limit": specs["cpu"]
            },
            "allocation": {
                "default": 1
            }
        }
        
        logger.info(f"Creating server: {name} with specs: {specs}")
        async with session.post(
            f"{domain}/api/application/servers",
            json=server_payload,
            headers=headers,
            ssl=False,
            timeout=aiohttp.ClientTimeout(total=30)
        ) as resp:
            if resp.status != 201:
                error_data = await resp.json()
                error_msg = error_data.get("errors", [{}])[0].get("detail", f"HTTP {resp.status}")
                logger.error(f"Server creation failed: {error_msg}")
                return None, f"{em.gagal}<b>Server creation failed: {error_msg}</b>"
            
            server_data = await resp.json()
            server_info = server_data["attributes"]
            logger.info(f"Server created with ID: {server_info.get('id')}")
        
        return {
            "user_id": user_id,
            "server_id": server_info.get("id"),
            "server_name": server_info.get("name"),
            "username": username,
            "email": email,
            "password": password,
            "specs": specs
        }, None
        
    except asyncio.TimeoutError:
        return None, f"{em.gagal}<b>Timeout connecting to panel</b>"
    except Exception as e:
        logger.error(f"Error creating server: {e}")
        return None, f"{em.gagal}<b>Error: {str(e)}</b>"

async def send_log(client, config, message_text):
    """Send log ke channel yang ditentukan"""
    try:
        log_channel = config.get("log_channel")
        if log_channel:
            await client.send_message(
                int(log_channel),
                f"<b>🔔 Cpanel Log</b>\n\n{message_text}"
            )
    except Exception as e:
        logger.warning(f"Could not send log: {e}")

@CMD.UBOT("1gb|2gb|3gb|4gb|5gb|6gb|7gb|8gb|9gb|10gb|unli|admin")
async def create_server_cmd(client, message):
    em = Emoji(client)
    await em.get()
    
    # Load config
    config = await load_config(client)
    if not config or not config.get("domain") or not config.get("plta"):
        return await message.reply(
            f"{em.gagal}<b>❌ Configuration not set</b>\n"
            f"<i>Use: .setcpanel domain|plta|pltc|egg|loc|log_channel</i>"
        )
    
    try:
        # Parse arguments
        try:
            args = message.text.split(" ", 1)[1].split(",")
            username = args[0].strip()
            target_id = args[1].strip()
        except:
            return await message.reply(
                f"{em.gagal}<b>Format salah!</b>\n"
                f"<i>Contoh: .1gb namapanel,idtele</i>"
            )
        
        server_type = message.command[0]
        proses = await message.reply(
            f"{em.proses}<b>Creating server {server_type.upper()}...</b>\n"
            f"<i>Username: {username}</i>"
        )
        
        # Create server via real API
        async with aiohttp.ClientSession() as session:
            server_info, error = await create_ptero_server(
                session, config, username, target_id, server_type, em
            )
        
        if error:
            return await proses.edit(error)
        
        # Format response
        specs = server_info["specs"]
        memory_gb = specs["memory"] / 1024
        disk_gb = specs["disk"] / 1024
        
        result = f"""
<blockquote><b>{em.sukses}Server Created Successfully!</b></blockquote>

<b>📊 Server Details:</b>
<b>├ Server ID:</b> <code>{server_info['server_id']}</code>
<b>├ Name:</b> <code>{server_info['server_name']}</code>
<b>├ Type:</b> <code>{server_type.upper()}</code>
<b>├ Memory:</b> <code>{int(memory_gb)}GB</code>
<b>├ Disk:</b> <code>{int(disk_gb)}GB</code>
<b>├ CPU:</b> <code>{specs['cpu']}%</code>

<b>🔐 Account Details:</b>
<b>├ User ID:</b> <code>{server_info['user_id']}</code>
<b>├ Email:</b> <code>{server_info['email']}</code>
<b>├ Username:</b> <code>{server_info['username']}</code>
<b>├ Password:</b> <code>{server_info['password']}</code>

<b>🌐 Panel:</b>
<b>└ URL:</b> <code>{config.get('domain')}</code>

<b>⚙️ Limits:</b>
<b>├ Databases:</b> <code>{specs['db']}</code>
<b>├ Backups:</b> <code>{specs['backups']}</code>
<b>├ Allocations:</b> <code>5</code>
"""
        
        # Send log
        log_msg = f"✅ Server Created\nUsername: {username}\nType: {server_type}\nServer ID: {server_info['server_id']}\nTarget: {target_id}"
        await send_log(client, config, log_msg)
        
        await proses.delete()
        return await message.reply(result)
        
    except Exception as e:
        logger.error(f"Error in create_server_cmd: {e}")
        return await proses.edit(f"{em.gagal}<b>Error: {str(e)}</b>")

@CMD.UBOT("setcpanel")
async def set_config_cmd(client, message):
    """Set cpanel configuration"""
    em = Emoji(client)
    await em.get()
    
    try:
        try:
            text = message.text.split(" ", 1)[1]
        except:
            return await message.reply(
                f"{em.gagal}<b>Format salah!</b>\n"
                f"<i>.setcpanel domain|plta|pltc|egg|loc|log_channel</i>\n\n"
                f"<b>Contoh:</b>\n"
                f"<code>.setcpanel https://panel.com|token_plta|token_pltc|1|1|log_channel_id</code>"
            )
        
        parts = [p.strip() for p in text.split("|")]
        
        if len(parts) < 5:
            return await message.reply(
                f"{em.gagal}<b>Minimal 5 parameter diperlukan!</b>\n"
                f"<i>.setcpanel domain|plta|pltc|egg|loc|[log_channel]</i>"
            )
        
        config = {
            "domain": parts[0],
            "plta": parts[1],
            "pltc": parts[2],
            "egg": parts[3],
            "loc": parts[4],
            "log_channel": parts[5] if len(parts) > 5 else None
        }
        
        # Validate domain format
        if not (config["domain"].startswith("http://") or config["domain"].startswith("https://")):
            return await message.reply(f"{em.gagal}<b>Domain harus diawali http:// atau https://</b>")
        
        # Save configuration
        await dB.set_var(client.me.id, "CPANEL_CONFIG", config)
        
        result = f"""
<blockquote><b>{em.sukses}Configuration Saved!</b></blockquote>

<b>📝 Configuration Details:</b>
<b>├ Domain:</b> <code>{config['domain']}</code>
<b>├ PLTA:</b> <code>{config['plta'][:20]}...</code>
<b>├ PLTC:</b> <code>{config['pltc'][:20]}...</code>
<b>├ Egg ID:</b> <code>{config['egg']}</code>
<b>├ Location ID:</b> <code>{config['loc']}</code>
<b>└ Log Channel:</b> <code>{config['log_channel'] or 'Not set'}</code>

<b>✅ Panel integration ready!</b>
<i>Now you can use .1gb, .2gb, ... .10gb, .unli, .admin</i>
"""
        
        return await message.reply(result)
        
    except Exception as e:
        logger.error(f"Error in setcpanel: {e}")
        return await message.reply(f"{em.gagal}<b>Error: {str(e)}</b>")

@CMD.UBOT("getcpanel")
async def get_config_cmd(client, message):
    """Get current cpanel configuration"""
    em = Emoji(client)
    await em.get()
    
    config = await load_config(client)
    
    if not config:
        return await message.reply(f"{em.gagal}<b>Configuration not found</b>")
    
    result = f"""
<blockquote><b>Current Cpanel Configuration</b></blockquote>

<b>Domain:</b> <code>{config.get('domain', 'N/A')}</code>
<b>PLTA:</b> <code>{config.get('plta', 'N/A')[:30]}...</code>
<b>PLTC:</b> <code>{config.get('pltc', 'N/A')[:30]}...</code>
<b>Egg ID:</b> <code>{config.get('egg', 'N/A')}</code>
<b>Location ID:</b> <code>{config.get('loc', 'N/A')}</code>
<b>Log Channel:</b> <code>{config.get('log_channel', 'Not set')}</code>
"""
    
    return await message.reply(result)
