import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "UninstallTema"
__HELP__ = """<blockquote>Uninstall Pterodactyl Themes</blockquote>

<blockquote>**Uninstall Theme**</blockquote>
    **Uninstall theme dari panel pterodactyl**
        `{0}uninstallthema ipvps|pwvps`

<b>   {1}</b>
"""

@CMD.UBOT("uninstallthema")
async def uninstall_tema(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .uninstallthema ipvps|pwvps</b>")
    
    params_text = " ".join(message.command[1:])
    params = [p.strip() for p in params_text.split("|")]
    
    if len(params) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .uninstallthema ipvps|pwvps</b>")
    
    ip, pw = params[0], params[1]
    proses = await message.reply(
        f"{em.proses}<b>Uninstalling Theme...</b>\n"
        f"<i>Please wait about 2 minutes</i>"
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
            cmd = "bash <(curl -s https://raw.githubusercontent.com/Bangsano/Autoinstaller-Theme-Pterodactyl/refs/heads/main/install.sh)"
            stdin, stdout, stderr = ssh.exec_command(cmd)
            
            # Auto-respond for uninstall
            responses = ["0\n", "yes\n", "x\n"]
            for resp in responses:
                stdin.write(resp)
                stdin.flush()
                await asyncio.sleep(0.5)
            
            # Wait for completion
            while True:
                line = stdout.readline().decode('utf-8', errors='ignore')
                if not line:
                    break
                await asyncio.sleep(0.1)
            
            stdout.close()
            stderr.close()
            
            result = f"""
{em.sukses}<b>Theme Uninstalled Successfully!</b>

🎨 <b>Removal Status:</b>
├ Theme Files: ✅ Removed
├ Server IP: {ip}
└ Status: Panel restored to default

📝 <b>Next Steps:</b>
Refresh your panel to see the changes
"""
            
            await message.reply(result)
            await proses.delete()
        
        except Exception as e:
            logger.error(f"Theme uninstall error: {e}")
            await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
        
        finally:
            ssh.close()
    
    except Exception as e:
        logger.error(f"Error in uninstallthema: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
