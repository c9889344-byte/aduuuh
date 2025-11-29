import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "InstallDepend"
__HELP__ = """<blockquote>Install Pterodactyl Dependencies</blockquote>

<blockquote>**Install Dependencies**</blockquote>
    **Install dependency Pterodactyl di VPS**
        `{0}installdepend ipvps|pwvps`

<b>   {1}</b>
"""

@CMD.UBOT("installdepend")
async def install_depend(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .installdepend ipvps|pwvps</b>")
    
    params_text = " ".join(message.command[1:])
    params = [p.strip() for p in params_text.split("|")]
    
    if len(params) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .installdepend ipvps|pwvps</b>")
    
    ip, pw = params[0], params[1]
    proses = await message.reply(
        f"{em.proses}<b>Installing Pterodactyl Dependencies...</b>\n"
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
            cmd = "bash <(curl -s https://raw.githubusercontent.com/KiwamiXq1031/installer-premium/refs/heads/main/zero.sh)"
            stdin, stdout, stderr = ssh.exec_command(cmd)
            
            # Auto-respond
            responses = ["11\n", "A\n", "Y\n", "Y\n"]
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
{em.sukses}<b>Dependencies Installed Successfully!</b>

📦 <b>Installation Complete</b>
├ Server: {ip}
├ Status: ✅ Ready
└ Next: Install Tema

<b>⚙️ Next Steps:</b>
Use .installtemaelysium or .installtemaenigma to continue
"""
            
            await message.reply(result)
            await proses.delete()
        
        except Exception as e:
            logger.error(f"Install depend error: {e}")
            await proses.edit(f"{em.gagal}<b>Installation Error: {str(e)[:100]}</b>")
        
        finally:
            ssh.close()
    
    except Exception as e:
        logger.error(f"Error in installdepend: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
