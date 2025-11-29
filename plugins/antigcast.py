import asyncio
import os
import re

from hydrogram import filters
from hydrogram.enums import ChatType
from hydrogram.errors.exceptions.bad_request_400 import MessageTooLong
from Zohun.helpers import CMD, Tools
from Zohun import zohun
from Zohun.database import dB

__MODULES__ = "Anti Gcast"
__HELP__ = """

<b>BANTUAN UNTUK ANTIGCAST</b>
<blockquote><b>
* PERINTAH :
- <code>{0}on</code> [on atau off] 
> UNTUK MENGHIDUPKAN ATAU MEMATIKAN ANTIGCAST

- <code>{0}listduar</code> 
> UNTUK MELIHAT DAFTAR PENGGUNA YANG DI BALCKLIST

- <code>{0}duar</code> 
> UNTUK MENAMBAH PENGGUNA KE DALAM DATABASE ANTIGCAST

- <code>{0}unduar</code> 
> UNTUK MENGHAPUS PENGGUNA DI DALAM DATABASE ANTIGCAST

- <code>{0}liat</code> 
> UNTUK MELIHAT APAKAH ANTIGCAST TELAH DI AKTIFKAN

- <code>{0}addgc</code> 
> UNTUK MENAMBAH GRUP SEBAGAI ANTIGCAST

- <code>{0}rmgc</code> 
> UNTUK MENGHAPUS GRUP SEBAGAI ANTIGCAST

- <code>{0}listgc</code> 
> UNTUK MELIHAT GRUP ANTIGCAST</b></i>

- <code>{0}b</code> balas ke pesan 
> UNTUK MENAMBAH PESAN ANTIGCAST

- <code>{0}cekbl</code> 
> UNTUK MENGECEK DAFTAR KATA YG DI BLACKLIST

- <code>{0}rmb</code> 
> UNTUK MENGHAPUS KATA YANG DI BLACKLIST
</b></blockquote>

"""


async def get_user_ids(client_id):
    """Get blacklisted user IDs"""
    user_ids = await dB.get_list_from_var(client_id, "ANTIGCAST_USERS") or []
    return [int(uid) for uid in user_ids]


async def get_blacklist_status(client_id):
    """Get antigcast on/off status"""
    status = await dB.get_var(client_id, "ANTIGCAST_STATUS")
    return status if status else False


async def set_blacklist_status(client_id, status):
    """Set antigcast on/off status"""
    await dB.set_var(client_id, "ANTIGCAST_STATUS", status)


async def get_chat_ids(client_id):
    """Get grup IDs where antigcast is active"""
    chat_ids = await dB.get_list_from_var(client_id, "ANTIGCAST_GROUPS") or []
    return [int(cid) for cid in chat_ids]


async def get_msg_ids(client_id):
    """Get blacklisted message patterns"""
    msg_ids = await dB.get_list_from_var(client_id, "ANTIGCAST_WORDS") or []
    return msg_ids


async def purge(message):
    await asyncio.sleep(0.5)
    await message.delete()


def get_message(message):
    msg = (
        message.reply_to_message
        if message.reply_to_message
        else "" if len(message.command) < 2 else " ".join(message.command[1:])
    )
    return msg


def emoji(alias):
    emojis = {
        "bintang": "<emoji id=5931592939514892319>⭐</emoji>",
        "loading": "<emoji id=5801044672658805468>*</emoji>",
        "proses": "<emoji id=6276248783525251352>🔄</emoji>",
        "gagal": "<emoji id=6278161560095426411>❌</emoji>",
        "done": "<emoji id=5852871561983299073>✅</emoji>",
        "upload": "<emoji id=5911100572508885928>♻</emoji>",
        "roses": "<emoji id=5341312820698948923>🙃</emoji>",
        "selesai": "<emoji id=5341576484446283436>😎</emoji>",
        "on": "<emoji id=6275808772715710450>🎚</emoji>",
        "off": "<emoji id=6276295366740543459>⛔</emoji>",
        "daftar": "<emoji id=5974045315391556490>📝</emoji>",
    }
    return emojis.get(alias, "Emoji tidak ditemukan.")


Q = emoji("bintang")
gagal = emoji("gagal")
prs = emoji("proses")
batal = emoji("gagal")
rs = emoji("roses")
sls = emoji("selesai")
dn = emoji("done")
on = emoji("on")
off = emoji("off")
dftr = emoji("daftar")


@CMD.UBOT("duar")
async def add_user_to_blacklist(c, m):
    if len(m.command) != 2 and not m.reply_to_message:
        await m.reply_text(
            f"{batal}**gunakan format** : `duar` **user id atau balas ke pesan untuk menambahkan ke daftar antigcast {Q}**",
            quote=True,
        )
        return

    if m.reply_to_message:
        user_id = m.reply_to_message.from_user.id
    else:
        try:
            user_id = int(m.command[1])
        except ValueError:
            try:
                user = await c.get_users(m.command[1])
                user_id = user.id
            except Exception:
                await m.reply_text(f"{gagal} Tidak dapat menemukan pengguna dengan username {m.command[1]}", quote=True)
                return

    user_ids = await get_user_ids(c.me.id)
    if user_id not in user_ids:
        await dB.add_to_var(c.me.id, "ANTIGCAST_USERS", user_id)
        await m.reply_text(f"{Q}**user dengan id** `{user_id}` **telah ditambahkan ke daftar antigcast** {dn}", quote=True)
    else:
        await m.reply_text(f"{dn}**user tersebut sudah ada dalam daftar antigcast {Q}**", quote=True)


@CMD.UBOT("listduar")
async def display_blacklist(client, message):
    user_ids = await get_user_ids(client.me.id)
    await message.reply_text(f"{dftr} ini hasilnya : `{user_ids}`\n", quote=True)


@CMD.UBOT("unduar")
async def remove_user_from_blacklist(c, m):
    if len(m.command) != 2 and not m.reply_to_message:
        await m.reply_text(
            f"{batal}**gunakan format** : `unduar` **user id atau balas ke pesan untuk menghapus dari daftar antigcast {Q}**",
            quote=True,
        )
        return

    if m.reply_to_message:
        user_id = m.reply_to_message.from_user.id
    else:
        user_id = int(m.command[1])

    user_ids = await get_user_ids(c.me.id)
    if user_id in user_ids:
        await dB.remove_from_var(c.me.id, "ANTIGCAST_USERS", user_id)
        await m.reply_text(f"{Q}**user dengan id** `{user_id}` **telah dihapus dalam daftar antigcast** {dn}", quote=True)
    else:
        await m.reply_text(f"{Q}**user tersebut tidak ada dalam daftar antigcast {gagal}**", quote=True)


@CMD.UBOT("liat")
async def checkstatus(client, message):
    cek = await get_blacklist_status(client.me.id)
    if cek:
        await message.reply_text(f"{Q}**anda sudah mengaktifkan antigcast**{dn}", quote=True)
    else:
        await message.reply_text(f"{Q}**anda belum mengaktifkan antigcast**{gagal}", quote=True)


@CMD.UBOT("on")
async def enable_blacklist(c, m):
    await set_blacklist_status(c.me.id, True)
    await m.reply_text(f"{Q}**antigcast user berhasil di aktifkan** {on}", quote=True)


@CMD.UBOT("off")
async def disable_blacklist(c, m):
    await set_blacklist_status(c.me.id, False)
    await m.reply_text(f"{Q}**antigcast user berhasil di matikan** {off}", quote=True)


@CMD.UBOT("addgc")
async def add_group_to_antigcast(c, m):
    type = (ChatType.GROUP, ChatType.SUPERGROUP)

    if m.chat.type not in type:
        await m.reply_text(f"{gagal}gunakan fitur ini di grup!")
        return

    chat_id = m.chat.id
    chat_ids = await get_chat_ids(c.me.id)
    if chat_id not in chat_ids:
        await dB.add_to_var(c.me.id, "ANTIGCAST_GROUPS", chat_id)
        await m.reply_text(f"{Q}**grup dengan id** `{chat_id}` **telah ditambahkan ke daftar antigcast** {dn}", quote=True)
    else:
        await m.reply_text(f"{dn}**grup tersebut sudah ada dalam daftar antigcast {Q}**", quote=True)


@CMD.UBOT("rmgc")
async def remove_group_from_antigcast(c, m):
    type = (ChatType.GROUP, ChatType.SUPERGROUP)
    if m.chat.type not in type:
        await m.reply_text(f"{gagal} Gunakan fitur ini di grup atau berikan ID grup", quote=True)
        return

    chat_id = None
    if len(m.command) >= 2:
        try:
            chat_id = int(m.command[1])
        except ValueError:
            await m.reply_text(f"{gagal} ID grup tidak valid", quote=True)
            return

    if not chat_id:
        chat_id = m.chat.id

    chat_ids = await get_chat_ids(c.me.id)
    if chat_id in chat_ids:
        await dB.remove_from_var(c.me.id, "ANTIGCAST_GROUPS", chat_id)
        await m.reply_text(f"{Q} Grup dengan ID {chat_id} telah dihapus dari daftar antigcast {dn}", quote=True)
    else:
        await m.reply_text(f"{Q} Grup dengan ID {chat_id} tidak ada dalam daftar antigcast {gagal}", quote=True)


@CMD.UBOT("listgc")
async def display_antigcast(c, m):
    chat_ids = await get_chat_ids(c.me.id)
    await m.reply_text(f"{dftr}**daftar grup antigcast** : `{chat_ids}` \n", quote=True)


@CMD.UBOT("b")
async def add_pesan(c, m):
    _rply = m.reply_to_message
    if not _rply:
        await m.reply(f"mohon balas ke pengguna")
        return
    
    user_text = _rply.text
    if not user_text:
        await m.reply("Pesan tidak memiliki text")
        return
    
    msg_ids = await get_msg_ids(c.me.id)
    if user_text not in msg_ids:
        await dB.add_to_var(c.me.id, "ANTIGCAST_WORDS", user_text)
        sukses = await m.reply_text(f"pesan {user_text} berhasil di tambahkan ke database{dn}", quote=True)
        await _rply.delete()
        await purge(m)
        await sukses.delete()
    else:
        X = await m.reply_text(f"pesan sudah ada di dalam database{gagal}", quote=True)
        await asyncio.sleep(0.5)
        await X.delete()


@CMD.UBOT("cekbl")
async def strdb(client, message):
    pesan = await get_msg_ids(client.me.id)
    try:
        await message.reply_text(str(pesan))
    except MessageTooLong:
        with open("db.txt", "a", encoding="utf-8") as file:
            file.write(f"{pesan}\n")
        kirim = await message.reply_document("db.txt")
        if kirim:
            os.remove("db.txt")


@CMD.UBOT("rmb")
async def remove_kata_from_blacklist(c, m):
    if len(m.command) != 2 and not m.reply_to_message:
        await m.reply_text(
            f"{batal}**gunakan format** : `rmkat` **kata atau balas ke pesan untuk menghapus dari daftar antigcast {Q}**",
            quote=True,
        )
        return

    if m.reply_to_message:
        user_text = m.reply_to_message.text
    else:
        user_text = " ".join(m.command[1:])

    msg_ids = await get_msg_ids(c.me.id)
    if user_text in msg_ids:
        await dB.remove_from_var(c.me.id, "ANTIGCAST_WORDS", user_text)
        await m.reply_text(f"{Q}**berhasil menghapus** `{user_text}` **dari daftar kata antigcast** {dn}", quote=True)
    else:
        await m.reply_text(f"{Q}**kata tersebut tidak ada dalam daftar antigcast {gagal}**", quote=True)


@zohun.on_message(filters.group & ~filters.me, group=75)
async def delete_messages(client, message):
    try:
        # Check if antigcast is enabled for this user
        blacklist_status = await get_blacklist_status(client.me.id)
        if not blacklist_status:
            return
        
        # Check if this group is in antigcast list
        chat_ids = await get_chat_ids(client.me.id)
        if message.chat.id not in chat_ids:
            return

        # Get blacklisted users
        user_ids = await get_user_ids(client.me.id)
        
        # Delete if message from blacklisted user
        if message.from_user and message.from_user.id in user_ids:
            return await message.delete()
        
        # Check for blacklisted words
        if message.text:
            user_msg_patterns = await get_msg_ids(client.me.id)
            for pattern in user_msg_patterns:
                try:
                    if bool(re.search(pattern, message.text, re.IGNORECASE)):
                        await message.reply_text(
                            f"{dn} <a href=tg://user?id={client.me.id}>{client.me.first_name} {client.me.last_name or ''}</a> TEXT TERDETECT DI DALAM BLACKLIST"
                        )
                        await asyncio.sleep(5)
                        await message.delete()
                        return
                except re.error:
                    # Invalid regex pattern, skip
                    continue
    except Exception:
        pass
