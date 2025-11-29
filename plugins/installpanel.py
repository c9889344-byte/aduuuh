import asyncio
import paramiko
from paramiko import SSHClient, AutoAddPolicy

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "InstallPanel"
__HELP__ = """<blockquote>Install Pterodactyl Panel & Wings</blockquote>

<blockquote>**Install Panel**</blockquote>
    **Install pterodactyl panel di VPS**
        `{0}installpanel` (ipvps|pwvps|panel.com|node.com|100000)

<b>   {1}</b>
"""

def execute_ssh_command(ssh, command, delay=0.2):
    """Execute SSH command"""
    try:
        stdin, stdout, stderr = ssh.exec_command(command)
        return stdin, stdout, stderr
    except Exception as e:
        logger.error(f"SSH exec error: {e}")
        return None, None, None

@CMD.UBOT("installpanel")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    
    try:
        text = message.text.split(" ", 1)[1]
        params = text.split("|")
        
        if len(params) < 5:
            return await message.reply(
                f"{em.gagal}<b>Format: .installpanel ipvps|pwvps|panel.com|node.com|100000</b>"
            )
        
        ip, pw, domain_panel, domain_node, ram_server = [p.strip() for p in params]
        password_panel = "admin1"
        
        proses = await message.reply(
            f"{em.proses}<b>Connecting to VPS...</b>\n"
            f"<i>IP: {ip}</i>"
        )
        
        # Connect SSH
        ssh = SSHClient()
        ssh.set_missing_host_key_policy(AutoAddPolicy())
        
        try:
            ssh.connect(ip, port=22, username="root", password=pw, timeout=10)
        except Exception as e:
            return await proses.edit(f"{em.gagal}<b>SSH Connection Failed: {str(e)}</b>")
        
        # Panel installation command
        panel_cmd = "bash <(curl -s https://pterodactyl-installer.se)"
        
        await proses.edit(
            f"{em.proses}<b>Installing Pterodactyl Panel...</b>\n"
            f"<i>This may take 10-20 minutes</i>"
        )
        
        try:
            # Execute panel installation
            stdin, stdout, stderr = ssh.exec_command(panel_cmd)
            
            # Auto-respond to prompts
            responses = [
                ("Input 0-6", "0"),
                ("(y/N)", "y"),
                ("Database name", ""),
                ("Database username", "admin"),
                ("Password", "admin"),
                ("timezone", "Asia/Jakarta"),
                ("email address", "admin@gmail.com"),
                ("Username", "admin"),
                ("First name", "admin"),
                ("Last name", "admin"),
                ("Password for the initial", password_panel),
                ("FQDN", domain_panel),
                ("UFW", "y"),
                ("HTTPS", "y"),
                ("appropriate number", "1"),
                ("I agree", "y"),
                ("Proceed anyways", "y"),
                ("(yes/no)", "y"),
                ("Continue with installation", "y"),
                ("Still assume SSL", "y"),
                ("Terms of Service", "y"),
                ("(A)gree/(C)ancel:", "A"),
            ]
            
            # Read output and send responses
            while True:
                line = stdout.readline().decode('utf-8')
                if not line:
                    break
                
                for prompt, response in responses:
                    if prompt in line:
                        stdin.write(response + "\n")
                        stdin.flush()
                        await asyncio.sleep(0.3)
                        break
                
                await asyncio.sleep(0.1)
            
            stdout.close()
            stderr.close()
            
            # Installation success
            result = f"""
<blockquote><b>{em.sukses}Panel Installation Successful!</b></blockquote>

<b>🔐 Panel Credentials:</b>
<b>├ Username:</b> <code>admin</code>
<b>├ Password:</b> <code>{password_panel}</code>
<b>├ Panel URL:</b> <code>https://{domain_panel}</code>

<b>🖥️ Installation Info:</b>
<b>├ IP VPS:</b> <code>{ip}</code>
<b>├ Domain Panel:</b> <code>{domain_panel}</code>
<b>├ Domain Node:</b> <code>{domain_node}</code>
<b>├ RAM Server:</b> <code>{ram_server}</code>

<b>⚙️ Next Steps:</b>
<b>1.</b> Login to panel at https://{domain_panel}
<b>2.</b> Add node in admin panel
<b>3.</b> Install wings on node server
"""
            
            await proses.delete()
            await message.reply(result)
            
        except Exception as e:
            logger.error(f"Panel installation error: {e}")
            await proses.edit(f"{em.gagal}<b>Installation Error: {str(e)}</b>")
        
        finally:
            ssh.close()
    
    except Exception as e:
        logger.error(f"Error in installpanel: {e}")
        return await message.reply(f"{em.gagal}<b>Error: {str(e)}</b>")
