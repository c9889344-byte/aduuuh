import asyncio
import aiohttp
import os
from hydrogram import enums, filters

from Zohun import zohun
from Zohun.database import dB
from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "AutoReply"
__HELP__ = """<blockquote>Command Help **AutoReply**</blockquote>

<blockquote>**Autoreply Modes**</blockquote>
    **Mode: Reply ALL pesan**
        `{0}autoreply all on` 
        
    **Mode: Reply hanya ke mention**
        `{0}autoreply reply on` 
        
    **Manage Autoreply**
        `{0}autoreply off` - Matikan
        `{0}autoreply status` - Lihat status

<b>Note: Per-user command. Setiap user punya setting sendiri.</b>

<b>   {1}</b>
"""

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

async def truncate_response(text, max_length=30):
    """Truncate response ke max_length tanpa memotong di tengah kalimat"""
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
    """Generate response using Groq AI dengan bahasa gaul santai"""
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

@CMD.UBOT("autoreply")
@CMD.ONLY_GROUP
async def autoreply_cmd(client, message):
    em = Emoji(client)
    await em.get()
    
    if len(message.command) < 2:
        return await message.reply(
            f"{em.gagal}<b>Format: .autoreply [all|reply] on atau .autoreply off</b>"
        )
    
    user_id = client.me.id
    chat_id = int(message.chat.id)
    storage_key = f"AUTOREPLY_{user_id}_{chat_id}"
    
    cmd1 = message.command[1].lower() if len(message.command) > 1 else ""
    
    # Handle: .autoreply status
    if cmd1 == "status":
        all_chats = await dB.get_var(user_id, "AUTOREPLY_ALL_CHATS") or []
        if not all_chats:
            return await message.reply(f"{em.gagal}<b>Autoreply belum diaktifkan</b>")
        
        msg = f"{em.sukses}<b>Autoreply Status</b>\n\n"
        for idx, info in enumerate(all_chats, 1):
            try:
                if isinstance(info, dict):
                    cid = int(info.get("chat_id", 0))
                    mode = info.get("mode", "unknown")
                    try:
                        chat = await client.get_chat(cid)
                        msg += f"{idx}. {chat.title} ({mode})\n"
                    except:
                        pass
            except:
                pass
        return await message.reply(msg if msg.count('\n') > 2 else f"{em.gagal}<b>Belum aktif</b>")
    
    # Handle: .autoreply off (turn off untuk chat ini)
    if cmd1 == "off":
        current_mode = await dB.get_var(user_id, storage_key)
        if not current_mode:
            return await message.reply(f"{em.gagal}<b>Autoreply tidak aktif di chat ini</b>")
        
        # Delete this chat's autoreply
        await dB.set_var(user_id, storage_key, None)
        all_chats = await dB.get_var(user_id, "AUTOREPLY_ALL_CHATS") or []
        all_chats = [c for c in all_chats if int(c.get("chat_id", 0)) != chat_id]
        await dB.set_var(user_id, "AUTOREPLY_ALL_CHATS", all_chats)
        
        return await message.reply(f"{em.sukses}<b>Autoreply Dimatikan</b>")
    
    # Handle: .autoreply [all|reply] on
    if len(message.command) < 3:
        return await message.reply(f"{em.gagal}<b>Format: .autoreply [all|reply] on</b>")
    
    mode = cmd1
    action = message.command[2].lower()
    
    if mode not in ["all", "reply"]:
        return await message.reply(f"{em.gagal}<b>Mode harus: all atau reply</b>")
    
    if action == "on":
        # Check if already active
        existing = await dB.get_var(user_id, storage_key)
        if existing:
            return await message.reply(f"{em.gagal}<b>Sudah aktif mode: {existing}</b>")
        
        await dB.set_var(user_id, storage_key, mode)
        all_chats = await dB.get_var(user_id, "AUTOREPLY_ALL_CHATS") or []
        all_chats.append({"chat_id": chat_id, "mode": mode})
        await dB.set_var(user_id, "AUTOREPLY_ALL_CHATS", all_chats)
        
        chat_title = message.chat.title or str(chat_id)
        return await message.reply(
            f"{em.sukses}<b>Autoreply Mode '{mode}' Aktif!</b>\n"
            f"<i>Chat: {chat_title}</i>"
        )
    else:
        return await message.reply(f"{em.gagal}<b>Action harus: on</b>")

@zohun.on_message(filters.group & ~filters.me & filters.text, group=75)
async def autoreply_handler(client, message):
    """Handle all messages untuk autoreply"""
    try:
        if not message.from_user:
            return
        if message.from_user.id == client.me.id:
            return
        
        # Skip jika sender adalah bot
        if message.from_user.is_bot:
            return
        
        user_id = client.me.id
        chat_id = int(message.chat.id)
        storage_key = f"AUTOREPLY_{user_id}_{chat_id}"
        
        # Check mode untuk chat ini
        mode = await dB.get_var(user_id, storage_key)
        if not mode:
            return
        
        # Mode "all" = reply SEMUA pesan
        if mode == "all":
            text = message.text or message.caption or ""
            if text:
                response = await get_groq_response(text)
                if response:
                    await message.reply(response)
        
        # Mode "reply" = hanya jika reply ke userbot
        elif mode == "reply":
            if message.reply_to_message and message.reply_to_message.from_user.id == user_id:
                text = message.text or message.caption or ""
                if text:
                    response = await get_groq_response(text)
                    if response:
                        await message.reply(response)
    
    except Exception as e:
        logger.error(f"Autoreply error: {e}")
