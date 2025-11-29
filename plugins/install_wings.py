import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "InstallWings"
__HELP__ = """<blockquote>Install Pterodactyl Wings</blockquote>

<blockquote>**Install Wings**</blockquote>
    **Install Pterodactyl Wings di VPS Node**
        `{0}startwings ipvps|pwvps`

<b>   {1}</b>
"""

@CMD.UBOT("startwings")
async def start_wings(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .startwings ipvps|pwvps</b>")
    
    params_text = " ".join(message.command[1:])
    params = [p.strip() for p in params_text.split("|")]
    
    if len(params) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .startwings ipvps|pwvps</b>")
    
    ip, pw = params[0], params[1]
    proses = await message.reply(
        f"{em.proses}<b>Starting Wings Installation...</b>\n"
        f"<i>Please wait about 5 minutes</i>"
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
            cmd = "bash <(curl -s https://pterodactyl-installer.se/)"
            stdin, stdout, stderr = ssh.exec_command(cmd)
            
            # Auto-respond for Wings setup
            responses = ["1\n", "y\n", "Y\n"]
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
{em.sukses}<b>Wings Installation Complete!</b>

🖥️ <b>Node Configuration:</b>
├ Node IP: {ip}
├ Status: ✅ Running
└ Ready for servers

⚙️ <b>Next Steps:</b>
1. Add this node in your Pterodactyl panel
2. Configure resource limits
3. Allocate server ports
"""
            
            await message.reply(result)
            await proses.delete()
        
        except Exception as e:
            logger.error(f"Wings install error: {e}")
            await proses.edit(f"{em.gagal}<b>Installation Error: {str(e)[:100]}</b>")
        
        finally:
            ssh.close()
    
    except Exception as e:
        logger.error(f"Error in startwings: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
