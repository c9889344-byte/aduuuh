import aiohttp
import asyncio

from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "DeployVercel"
__HELP__ = """<blockquote>Deploy to Vercel</blockquote>

<blockquote>**Deploy Commands**</blockquote>
    **Deploy project ke Vercel**
        `{0}deploy <token_vercel>|<repo_url>`

<b>Note: Butuh Vercel API token dan repo URL</b>

<b>   {1}</b>
"""

@CMD.UBOT("deploy")
async def deploy_vercel(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(
            f"{em.gagal}<b>Format: .deploy token|repo_url</b>\n"
            f"Contoh: .deploy abcd1234|https://github.com/user/project"
        )
    
    params_text = " ".join(message.command[1:])
    params = [p.strip() for p in params_text.split("|")]
    
    if len(params) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .deploy token|repo_url</b>")
    
    token, repo_url = params[0], params[1]
    proses = await message.reply(f"{em.proses}<b>Starting Vercel deployment...</b>")
    
    try:
        async with aiohttp.ClientSession() as session:
            # Create deployment
            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "name": repo_url.split("/")[-1].replace(".git", ""),
                "gitRepository": {
                    "repo": repo_url,
                    "type": "github"
                }
            }
            
            async with session.post(
                "https://api.vercel.com/v13/deployments",
                json=payload,
                headers=headers,
                timeout=aiohttp.ClientTimeout(total=30)
            ) as resp:
                if resp.status not in [200, 201]:
                    data = await resp.text()
                    return await proses.edit(f"{em.gagal}<b>Deployment failed: {data[:200]}</b>")
                
                data = await resp.json()
                deployment_url = data.get("url", "https://vercel.com")
                project_name = data.get("name", "Project")
                
                result = f"""
{em.sukses}<b>Vercel Deployment Success!</b>

📦 <b>Project:</b> {project_name}
🔗 <b>URL:</b> https://{deployment_url}
🔄 <b>Status:</b> Building...

⏳ Deployment sedang berjalan. Check progress di vercel.com
"""
                
                await message.reply(result)
                await proses.delete()
    
    except asyncio.TimeoutError:
        await proses.edit(f"{em.gagal}<b>Request timeout</b>")
    except Exception as e:
        logger.error(f"Deploy error: {e}")
        await proses.edit(f"{em.gagal}<b>Error: {str(e)[:100]}</b>")
