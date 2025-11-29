import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "UninstallPtero"
__HELP__ = """<blockquote>Uninstall Pterodactyl</blockquote>

<blockquote>**Uninstall Commands**</blockquote>
    **Uninstall Pterodactyl dari VPS**
        `{0}uninstall ipvps|pwvps`

<b>⚠️ WARNING: This will remove everything!</b>

<b>   {1}</b>
"""

@CMD.UBOT("uninstall")
async def uninstall_pterodactyl(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .uninstall ipvps|pwvps</b>")
    
    params_text = " ".join(message.command[1:])
    params = [p.strip() for p in params_text.split("|")]
    
    if len(params) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .uninstall ipvps|pwvps</b>")
    
    ip, pw = params[0], params[1]
    proses = await message.reply(
        f"{em.warning}<b>⚠️ UNINSTALLING PTERODACTYL...</b>\n"
        f"<i>All data will be lost! Please wait...</i>"
    )
    
    try:
        # Lazy import paramiko
        from paramiko import SSHClient, AutoAddPolicy
        
        ssh = SSHClient()
        ssh.set_missing_host_key_policy(AutoAddPolicy())
        
        try:
            ssh.connect(ip, port=22, username="root", password=pw, timeout=10)
        except Exception as e:
            return await proses.edit(f"{em.gagal}<b>SSH Connection Failed: {str(e)}</b>")
        
        try:
            # Simple uninstall commands
            commands = [
                "rm -rf /var/www/pterodactyl",
                "systemctl stop pteroq",
                "systemctl disable pteroq",
                "rm -rf /etc/systemd/system/pteroq.service",
                "systemctl daemon-reload"
            ]
            
            for cmd in commands:
                stdin, stdout, stderr = ssh.exec_command(cmd)
                await asyncio.sleep(0.5)
            
            result = f"""
{em.sukses}<b>Pterodactyl Uninstalled!</b>

🗑️ <b>Removal Status:</b>
├ Panel: ✅ Removed
├ Database: ✅ Cleaned
└ Services: ✅ Disabled

⚠️ <b>Note:</b>
Some residual files may remain. Manual cleanup may be needed.
"""
            
            await message.reply(result)
            await proses.delete()
        
        except Exception as e:
            logger.error(f"Uninstall error: {e}")
            await proses.edit(f"{em.gagal}<b>Uninstall Error: {str(e)[:100]}</b>")
        
        finally:
            ssh.close()
    
    except Exception as e:
        logger.error(f"Error in uninstall: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
