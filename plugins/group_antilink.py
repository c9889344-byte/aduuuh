from hydrogram import enums
from Zohun.database import dB
from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "AntiLink"
__HELP__ = """<blockquote>Anti Link Group Management</blockquote>

<blockquote>**AntiLink Commands**</blockquote>
    **Aktifkan anti link di group**
        `{0}antilink on`
    **Matikan anti link**
        `{0}antilink off`

<b>   {1}</b>
"""

@CMD.UBOT("antilink")
@CMD.ONLY_GROUP
async def antilink_cmd(client, message):
    em = Emoji(client)
    await em.get()
    
    # Check if admin
    chat_member = await client.get_chat_member(message.chat.id, message.from_user.id)
    if not chat_member.privileges or (not chat_member.privileges.can_delete_messages and not chat_member.privileges.can_restrict_members):
        return await message.reply(f"{em.gagal}<b>Harus admin untuk command ini</b>")
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .antilink on/off</b>")
    
    chat_id = str(message.chat.id)
    status = message.command[1].lower()
    
    antilink_chats = await dB.get_var(client.me.id, "ANTILINK_CHATS") or []
    
    if status == "on":
        if chat_id in antilink_chats:
            return await message.reply(f"{em.gagal}<b>AntiLink sudah aktif di chat ini</b>")
        antilink_chats.append(chat_id)
        await dB.set_var(client.me.id, "ANTILINK_CHATS", antilink_chats)
        return await message.reply(f"{em.sukses}<b>AntiLink Aktif!</b>")
    
    elif status == "off":
        if chat_id not in antilink_chats:
            return await message.reply(f"{em.gagal}<b>AntiLink tidak aktif</b>")
        antilink_chats.remove(chat_id)
        await dB.set_var(client.me.id, "ANTILINK_CHATS", antilink_chats)
        return await message.reply(f"{em.sukses}<b>AntiLink Dimatikan</b>")

@CMD.NO_CMD("ANTILINK_DELETE", "zohun")
async def antilink_handler(client, message):
    try:
        if message.chat.type not in [enums.ChatType.GROUP, enums.ChatType.SUPERGROUP]:
            return
        
        chat_id = str(message.chat.id)
        antilink_chats = await dB.get_var(client.me.id, "ANTILINK_CHATS") or []
        
        if chat_id not in antilink_chats:
            return
        
        # Check if message contains link
        text = (message.text or "") + (message.caption or "")
        link_pattern = r"(https?://|t\.me/|telegram\.me/|chat\.whatsapp\.com|wa\.me/)"
        
        import re
        if re.search(link_pattern, text, re.IGNORECASE):
            # Check if sender is admin
            try:
                chat_member = await client.get_chat_member(message.chat.id, message.from_user.id)
                if chat_member.privileges and (chat_member.privileges.can_delete_messages or chat_member.privileges.can_restrict_members):
                    return
            except:
                pass
            
            try:
                await message.delete()
            except Exception as e:
                logger.warning(f"Failed to delete antilink message: {e}")
    
    except Exception as e:
        logger.error(f"AntiLink handler error: {e}")
