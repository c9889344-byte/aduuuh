from hydrogram import enums
from Zohun.database import dB
from Zohun.helpers import CMD, Emoji
from Zohun.logger import logger

__MODULES__ = "AntiMedia"
__HELP__ = """<blockquote>Anti Media Group Management</blockquote>

<blockquote>**AntiMedia Commands**</blockquote>
    **Aktifkan anti media (foto/video) di group**
        `{0}antimedia on`
    **Matikan anti media**
        `{0}antimedia off`

<b>   {1}</b>
"""

@CMD.UBOT("antimedia")
@CMD.ONLY_GROUP
async def antimedia_cmd(client, message):
    em = Emoji(client)
    await em.get()
    
    # Check if admin
    chat_member = await client.get_chat_member(message.chat.id, message.from_user.id)
    if not chat_member.privileges or (not chat_member.privileges.can_delete_messages and not chat_member.privileges.can_restrict_members):
        return await message.reply(f"{em.gagal}<b>Harus admin untuk command ini</b>")
    
    if len(message.command) < 2:
        return await message.reply(f"{em.gagal}<b>Format: .antimedia on/off</b>")
    
    chat_id = str(message.chat.id)
    status = message.command[1].lower()
    
    antimedia_chats = await dB.get_var(client.me.id, "ANTIMEDIA_CHATS") or []
    
    if status == "on":
        if chat_id in antimedia_chats:
            return await message.reply(f"{em.gagal}<b>AntiMedia sudah aktif</b>")
        antimedia_chats.append(chat_id)
        await dB.set_var(client.me.id, "ANTIMEDIA_CHATS", antimedia_chats)
        return await message.reply(f"{em.sukses}<b>AntiMedia Aktif!</b>")
    
    elif status == "off":
        if chat_id not in antimedia_chats:
            return await message.reply(f"{em.gagal}<b>AntiMedia tidak aktif</b>")
        antimedia_chats.remove(chat_id)
        await dB.set_var(client.me.id, "ANTIMEDIA_CHATS", antimedia_chats)
        return await message.reply(f"{em.sukses}<b>AntiMedia Dimatikan</b>")

@CMD.NO_CMD("ANTIMEDIA_DELETE", "zohun")
async def antimedia_handler(client, message):
    try:
        if message.chat.type not in [enums.ChatType.GROUP, enums.ChatType.SUPERGROUP]:
            return
        
        chat_id = str(message.chat.id)
        antimedia_chats = await dB.get_var(client.me.id, "ANTIMEDIA_CHATS") or []
        
        if chat_id not in antimedia_chats:
            return
        
        # Check if message has photo or video
        if not (message.photo or message.video):
            return
        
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
            logger.warning(f"Failed to delete antimedia message: {e}")
    
    except Exception as e:
        logger.error(f"AntiMedia handler error: {e}")
