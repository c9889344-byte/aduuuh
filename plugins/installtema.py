import asyncio
import paramiko
from paramiko import SSHClient, AutoAddPolicy

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "InstallTema"
__HELP__ = """<blockquote>Install Pterodactyl Panel Themes</blockquote>

<blockquote>**Install Tema Elysium**</blockquote>
    **Install tema Elysium di panel pterodactyl**
        `{0}installtemaelysium` (ipvps|pwvps)

<blockquote>**Install Tema Enigma**</blockquote>
    **Install tema Enigma di panel pterodactyl**
        `{0}installtemaenigma` (ipvps|pwvps|wa|gc1|gc2|ch)

<b>   {1}</b>
"""

def send_responses(stdin, responses, delay=0.2):
    """Send multiple responses to SSH"""
    for response in responses:
        stdin.write(response + "\n")
        stdin.flush()

@CMD.UBOT("installtemaelysium")
async def install_tema_elysium(client, message):
    em = Emoji(client)
    await em.get()
    
    try:
        text = message.text.split(" ", 1)[1]
        params = text.split("|")
        
        if len(params) < 2:
            return await message.reply(
                f"{em.gagal}<b>Format: .installtemaelysium ipvps|pwvps</b>"
            )
        
        ip, pw = [p.strip() for p in params[:2]]
        
        proses = await message.reply(
            f"{em.proses}<b>Installing Elysium Theme...</b>\n"
            f"<i>Please wait about 3 minutes</i>"
        )
        
        # Connect SSH
        ssh = SSHClient()
        ssh.set_missing_host_key_policy(AutoAddPolicy())
        
        try:
            ssh.connect(ip, port=22, username="root", password=pw, timeout=10)
        except Exception as e:
            return await proses.edit(f"{em.gagal}<b>SSH Connection Failed: {str(e)}</b>")
        
        try:
            # Install command
            cmd = "bash <(curl -s https://raw.githubusercontent.com/Bangsano/Autoinstaller-Theme-Pterodactyl/refs/heads/main/install.sh)"
            
            stdin, stdout, stderr = ssh.exec_command(cmd)
            
            # Send responses for Elysium menu
            responses = ["11", "yes", "x"]  # Select Elysium, confirm, exit
            send_responses(stdin, responses)
            
            # Wait for completion
            while True:
                line = stdout.readline().decode('utf-8')
                if not line:
                    break
                await asyncio.sleep(0.05)
            
            stdout.close()
            stderr.close()
            
            result = f"""
<blockquote><b>{em.sukses}Elysium Theme Installed Successfully!</b></blockquote>

<b>🎨 Theme Details:</b>
<b>├ Theme Name:</b> <code>Elysium</code>
<b>├ Server IP:</b> <code>{ip}</code>
<b>├ Status:</b> <code>✅ Installed</code>

<b>📝 Next Steps:</b>
Clear browser cache and refresh your panel
"""
            
            await proses.delete()
            await message.reply(result)
            
        except Exception as e:
            logger.error(f"Theme installation error: {e}")
            await proses.edit(f"{em.gagal}<b>Installation Error: {str(e)}</b>")
        
        finally:
            ssh.close()
    
    except Exception as e:
        logger.error(f"Error in installtemaelysium: {e}")
        return await message.reply(f"{em.gagal}<b>Error: {str(e)}</b>")

@CMD.UBOT("installtemaenigma")
async def install_tema_enigma(client, message):
    em = Emoji(client)
    await em.get()
    
    try:
        text = message.text.split(" ", 1)[1]
        params = text.split("|")
        
        if len(params) < 6:
            return await message.reply(
                f"{em.gagal}<b>Format: .installtemaenigma ipvps|pwvps|wa|gc1|gc2|ch</b>"
            )
        
        ip, pw, linkwa, linkgc1, linkgc2, linkch = [p.strip() for p in params[:6]]
        
        # Validate WhatsApp link
        if not linkwa.startswith("https://wa.me/"):
            return await message.reply(
                f"{em.gagal}<b>WhatsApp link format: https://wa.me/62xxx</b>"
            )
        
        proses = await message.reply(
            f"{em.proses}<b>Installing Enigma Theme...</b>\n"
            f"<i>Please wait about 3 minutes</i>"
        )
        
        # Connect SSH
        ssh = SSHClient()
        ssh.set_missing_host_key_policy(AutoAddPolicy())
        
        try:
            ssh.connect(ip, port=22, username="root", password=pw, timeout=10)
        except Exception as e:
            return await proses.edit(f"{em.gagal}<b>SSH Connection Failed: {str(e)}</b>")
        
        try:
            # Install command
            cmd = "bash <(curl -s https://raw.githubusercontent.com/Bangsano/Autoinstaller-Theme-Pterodactyl/refs/heads/main/install.sh)"
            
            stdin, stdout, stderr = ssh.exec_command(cmd)
            
            # Send responses for Enigma menu
            responses = [
                "12",  # Select Enigma
                "yes",  # Confirm
                linkwa,  # WhatsApp link
                linkgc1,  # GC 1 link
                linkgc2,  # GC 2 link
                linkch,  # Channel link
                "x"  # Exit
            ]
            send_responses(stdin, responses, delay=0.5)
            
            # Wait for completion
            while True:
                line = stdout.readline().decode('utf-8')
                if not line:
                    break
                await asyncio.sleep(0.05)
            
            stdout.close()
            stderr.close()
            
            result = f"""
<blockquote><b>{em.sukses}Enigma Theme Installed Successfully!</b></blockquote>

<b>🎨 Theme Details:</b>
<b>├ Theme Name:</b> <code>Enigma</code>
<b>├ Server IP:</b> <code>{ip}</code>
<b>├ Status:</b> <code>✅ Installed</code>

<b>📞 Configured Links:</b>
<b>├ WhatsApp:</b> <code>{linkwa}</code>
<b>├ Group Chat 1:</b> <code>{linkgc1}</code>
<b>├ Group Chat 2:</b> <code>{linkgc2}</code>
<b>├ Channel:</b> <code>{linkch}</code>

<b>📝 Next Steps:</b>
Clear browser cache and refresh your panel
"""
            
            await proses.delete()
            await message.reply(result)
            
        except Exception as e:
            logger.error(f"Theme installation error: {e}")
            await proses.edit(f"{em.gagal}<b>Installation Error: {str(e)}</b>")
        
        finally:
            ssh.close()
    
    except Exception as e:
        logger.error(f"Error in installtemaenigma: {e}")
        return await message.reply(f"{em.gagal}<b>Error: {str(e)}</b>")
