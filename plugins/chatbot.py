import asyncio
import aiohttp
import os

from hydrogram import enums, filters

from Zohun import zohun
from Zohun.database import dB
from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "Chatbot"
__HELP__ = """<blockquote>Command Help **Chatbot**</blockquote>

<blockquote>**Chatbot Commands**</blockquote>
    **Enable Chatbot**
        `{0}chatbot on`
    **Disable Chatbot**
        `{0}chatbot off`
    **Check Status**
        `{0}chatbot status`

<b>Note: Chatbot akan balas jika ada yang reply pesan bot</b>

<b>   {1}</b>
"""

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

async def truncate_response(text, max_length=30):
    """Truncate response ke max_length"""
    if len(text) <= max_length:
        return text
    truncated = text[:max_length]
    last_punctuation = -1
    for i, char in enumerate(truncated):
        if char in '.!?,;:':
            last_punctuation = i
    if last_punctuation > 0:
        return truncated[:last_punctuation + 1]
    last_space = truncated.rfind(' ')
    if last_space > 0:
        return truncated[:last_space]
    return truncated

async def get_groq_response(user_message):
    """Generate response using Groq AI"""
    if not GROQ_API_KEY:
        return None
    try:
        system_prompt = """Kamu adalah cowo Jakarta gaul yang santai. 
Jawab singkat maksimal 30 karakter. 
Pake bahasa gaul: gue, lu, bro, wkwk, mantap, oke, sip, yoi, asik, keren.
Langsung to the point, santai aja."""

        payload = {
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": str(user_message)}
            ],
            "temperature": 0.7,
            "max_tokens": 50,
            "top_p": 1,
            "stream": False
        }
        
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=aiohttp.ClientTimeout(total=10)
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    response_text = data["choices"][0]["message"]["content"].strip()
                    response_text = await truncate_response(response_text, max_length=30)
                    return response_text
        return None
    except Exception as e:
        logger.warning(f"Groq error: {e}")
        return None

@CMD.UBOT("chatbot")
async def chatbot_cmd(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(
            f"{em.gagal}<b>Format: .chatbot [on|off] atau .chatbot status</b>"
        )
    
    user_id = client.me.id
    storage_key = f"CHATBOT_{user_id}"
    action = message.command[1].lower()
    
    if action == "status":
        chatbot_active = await dB.get_var(user_id, storage_key)
        status = "✅ AKTIF" if chatbot_active else "❌ MATI"
        return await message.reply(f"<b>Chatbot Status</b>\n{status}")
    
    elif action == "on":
        chatbot_active = await dB.get_var(user_id, storage_key)
        if chatbot_active:
            return await message.reply(f"{em.gagal}<b>Chatbot sudah aktif</b>")
        
        await dB.set_var(user_id, storage_key, True)
        return await message.reply(
            f"{em.sukses}<b>Chatbot Diaktifkan!</b>\n"
            f"<i>Bot akan balas jika ada yang reply pesan</i>"
        )
    
    elif action == "off":
        chatbot_active = await dB.get_var(user_id, storage_key)
        if not chatbot_active:
            return await message.reply(f"{em.gagal}<b>Chatbot sudah mati</b>")
        
        await dB.set_var(user_id, storage_key, False)
        return await message.reply(f"{em.sukses}<b>Chatbot Dimatikan</b>")

@zohun.on_message(filters.group & ~filters.me & filters.text & filters.reply, group=75)
async def chatbot_handler(client, message):
    """Handle chatbot replies"""
    try:
        # Skip jika tidak ada reply_to_message
        if not message.reply_to_message:
            return
        
        # Skip jika bukan reply ke userbot
        if message.reply_to_message.from_user.id != client.me.id:
            return
        
        user_id = client.me.id
        storage_key = f"CHATBOT_{user_id}"
        chatbot_active = await dB.get_var(user_id, storage_key)
        
        if not chatbot_active:
            return
        
        # Reply to the message with AI
        text = message.text or message.caption or ""
        if text:
            response = await get_groq_response(text)
            if response:
                await message.reply(response)
    
    except Exception as e:
        logger.error(f"Chatbot error: {e}")
