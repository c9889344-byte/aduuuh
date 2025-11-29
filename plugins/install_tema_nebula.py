import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "InstallTemaNebula"
__HELP__ = """<blockquote>Install Pterodactyl Nebula Theme</blockquote>

<blockquote>**Install Tema Nebula**</blockquote>
    **Install tema Nebula di panel pterodactyl**
        `{0}installtemanetbula ipvps|pwvps`

<b>   {1}</b>
"""

@CMD.UBOT("installtemanebula")
async def install_tema_nebula(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .installtemanebula ipvps|pwvps</b>")
    
    params_text = " ".join(message.command[1:])
    params = [p.strip() for p in params_text.split("|")]
    
    if len(params) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .installtemanebula ipvps|pwvps</b>")
    
    ip, pw = params[0], params[1]
    proses = await message.reply(
        f"{em.proses}<b>Installing Nebula Theme...</b>\n"
        f"<i>Please wait about 3 minutes</i>"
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
            
            # Auto-respond for Nebula theme
            responses = ["2\n", "y\n", "x\n"]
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
{em.sukses}<b>Nebula Theme Installed Successfully!</b>

🎨 <b>Theme Details:</b>
├ Theme Name: Nebula
├ Server IP: {ip}
└ Status: ✅ Installed

📝 <b>Next Steps:</b>
Clear browser cache and refresh your panel
"""
            
            await message.reply(result)
            await proses.delete()
        
        except Exception as e:
            logger.error(f"Tema nebula install error: {e}")
            await proses.edit(f"{em.gagal}<b>Installation Error: {str(e)[:100]}</b>")
        
        finally:
            ssh.close()
    
    except Exception as e:
        logger.error(f"Error in installtemanebula: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
