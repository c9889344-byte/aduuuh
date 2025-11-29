import asyncio
import random
from io import BytesIO

from hydrogram import enums
from hydrogram.errors import (ChannelInvalid, ChannelPrivate, ChatAdminRequired,
                             FloodWait, PeerIdInvalid, UserAdminInvalid,
                             UsernameInvalid, UsernameNotOccupied,
                             UserNotParticipant)
from hydrogram.raw.functions.messages import DeleteHistory
from hydrogram.types import ChatPermissions, InlineKeyboardButton, InlineKeyboardMarkup

from config import DEVS
from Zohun.database import dB
from Zohun.helpers import CMD, Emoji, task
from Zohun.logger import logger

TASK_STORAGE = {}

__MODULES__ = "Global"
__HELP__ = """<blockquote>Command Help **Global**</blockquote>

<blockquote>**Global ban**</blockquote>
    **You can global banned user from all chats youre admins**
        `{0}gban` (username)
    **Un-global ban user from all chats youre admins**
        `{0}ungban` (username)
    **View user you have gbanned**
        `{0}gbanlist`
    **View chats where you are admin**
        `{0}mychats`
        
<blockquote>**Global mute**</blockquote>
    **Mute the user from all chats youre admins**
        `{0}gmute` (username)
    **Un-global mute the user from all chats youre admins**
        `{0}ungmute` (username)
    **View user you have gmuted**
        `{0}gmutelist`

<b>   {1}</b>
"""


async def get_admin_chats_with_ban_rights(client):
    """
    Get all chats where user has admin rights with ban permissions.
    Returns list of dicts with chat info.
    """
    admin_chats = []
    total_scanned = 0
    
    try:
        async for dialog in client.get_dialogs(limit=500):
            total_scanned += 1
            try:
                chat = dialog.chat
                if not chat:
                    continue
                    
                if chat.type not in [enums.ChatType.GROUP, enums.ChatType.SUPERGROUP, enums.ChatType.CHANNEL]:
                    continue
                
                try:
                    member = await client.get_chat_member(chat.id, client.me.id)
                    is_admin = member.status in [
                        enums.ChatMemberStatus.ADMINISTRATOR,
                        enums.ChatMemberStatus.OWNER
                    ]
                    
                    if not is_admin:
                        continue
                        
                    can_ban = False
                    if member.status == enums.ChatMemberStatus.OWNER:
                        can_ban = True
                    elif member.privileges and member.privileges.can_restrict_members:
                        can_ban = True
                    
                    if can_ban:
                        admin_chats.append({
                            'id': chat.id,
                            'title': chat.title or str(chat.id),
                            'type': str(chat.type)
                        })
                        
                except (ChannelInvalid, ChannelPrivate, UserNotParticipant):
                    continue
                except FloodWait as e:
                    await asyncio.sleep(e.value + random.uniform(0.5, 1.5))
                    continue
                except Exception:
                    continue
                    
                await asyncio.sleep(0.05)
                
            except Exception:
                continue
                
    except Exception as e:
        logger.error(f"Error fetching dialogs: {e}")
    
    logger.info(f"Scanned {total_scanned} dialogs, found {len(admin_chats)} admin chats with ban rights")
    return admin_chats


@CMD.UBOT("mychats", sudo=False)
@CMD.FAKEDEV("mychats")
async def _(client, message):
    """Show all chats where user has admin rights with ban permissions"""
    em = Emoji(client)
    await em.get()
    proses = await message.reply(f"{em.proses}<b>Scanning all chats for admin rights...</b>")
    
    try:
        admin_chats = await get_admin_chats_with_ban_rights(client)
        
        if not admin_chats:
            return await proses.edit(f"{em.gagal}<b>No chats found with admin/ban permissions!</b>")
        
        groups = [c for c in admin_chats if 'GROUP' in c['type']]
        channels = [c for c in admin_chats if 'CHANNEL' in c['type']]
        
        teks = f"""<blockquote><b>{em.sukses}Your Admin Chats with Ban Rights</b></blockquote>

<b>{em.profil}Total Groups: {len(groups)}</b>
<b>{em.msg}Total Channels: {len(channels)}</b>
<b>{em.robot}Total: {len(admin_chats)}</b>
"""
        await proses.edit(teks)
        
    except Exception as e:
        await proses.edit(f"{em.gagal}<b>Error: {str(e)}</b>")


@CMD.UBOT("gban", sudo=False)
@CMD.FAKEDEV("gban")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    proses_ = await em.get_costum_text()
    reply = message.reply_to_message
    proses = await message.reply(f"<b>{em.proses}{proses_[4]}</b>")
    
    try:
        target = reply.from_user.id if reply else message.text.split()[1]
    except (AttributeError, IndexError):
        return await proses.edit(
            f"{em.gagal}<b>You need to specify a user to gban (either by reply or username/ID)!</b>"
        )
    
    task_id = task.start_task()
    prefiX = client.get_prefix(client.me.id)
    
    try:
        user = await client.get_users(target)
    except (PeerIdInvalid, KeyError, UsernameInvalid, UsernameNotOccupied):
        task.end_task(task_id)
        return await proses.edit(f"{em.gagal}<b>You need meet before interact!!</b>")
    
    mention = user.mention
    user_id = user.id
    
    if user_id == client.me.id:
        task.end_task(task_id)
        return await proses.edit(f"{em.gagal}<b>Go to the heal now!!</b>")
    
    if user_id in DEVS:
        task.end_task(task_id)
        try:
            await client.send_message(
                user_id, "<b>I try to do global banned your account!!</b>"
            )
        except Exception:
            pass
        return await proses.edit(
            f"{em.gagal}<b>User: {user_id}|{mention} is a developer!!</b>"
        )
    
    db_gban = await dB.get_list_from_var(client.me.id, "GBANNED")
    if user_id in db_gban:
        task.end_task(task_id)
        return await proses.edit(f"{em.gagal}<b>User already in gbanned</b>")
    
    await proses.edit(
        f"{em.proses}<b>Scanning chats for admin permissions...</b>\n"
        f"<i>Task ID: <code>{task_id}</code></i>"
    )
    
    admin_chats = await get_admin_chats_with_ban_rights(client)
    
    if not admin_chats:
        task.end_task(task_id)
        return await proses.edit(
            f"{em.gagal}<b>No chats found where you have ban permissions!</b>"
        )
    
    cancel_btn = InlineKeyboardMarkup([[
        InlineKeyboardButton("❌ Cancel", callback_data=f"cancel_gban_{task_id}")
    ]])
    TASK_STORAGE[f"gban_{task_id}"] = message.from_user.id
    await proses.edit(
        f"{em.proses}<b>Found {len(admin_chats)} chats with ban rights!</b>\n"
        f"<i>Starting global ban... Task ID: <code>{task_id}</code></i>",
        reply_markup=cancel_btn
    )
    
    done = 0
    fail = 0
    skipped = 0
    errors_detail = []
    
    try:
        for idx, chat_info in enumerate(admin_chats):
            if not task.is_active(task_id):
                task.end_task(task_id)
                return await proses.edit(f"{em.gagal}Gbanned cancelled at {idx}/{len(admin_chats)}.")
            
            chat_id = chat_info['id']
            chat_title = chat_info['title'][:20]
            
            try:
                await client.ban_chat_member(chat_id, user_id)
                done += 1
                logger.info(f"GBAN: Banned {user_id} from {chat_id} ({chat_title})")
                
                delay = random.uniform(0.3, 0.6)
                await asyncio.sleep(delay)
                
            except FloodWait as e:
                wait_time = e.value + random.uniform(1, 3)
                logger.warning(f"GBAN: FloodWait {e.value}s for {chat_id}, waiting {wait_time:.1f}s")
                await asyncio.sleep(wait_time)
                
                try:
                    await client.ban_chat_member(chat_id, user_id)
                    done += 1
                    logger.info(f"GBAN: Banned {user_id} from {chat_id} after FloodWait")
                except Exception as retry_err:
                    fail += 1
                    errors_detail.append(f"{chat_title}: {type(retry_err).__name__}")
                    logger.error(f"GBAN: Failed {chat_id} after FloodWait: {retry_err}")
                    
            except (ChannelInvalid, ChannelPrivate) as e:
                skipped += 1
                logger.warning(f"GBAN: Skipped {chat_id} - {type(e).__name__}")
                
            except (ChatAdminRequired, UserAdminInvalid) as e:
                skipped += 1
                logger.warning(f"GBAN: No admin rights in {chat_id} - {type(e).__name__}")
                
            except UserNotParticipant:
                done += 1
                logger.info(f"GBAN: User {user_id} not in {chat_id}, counting as success")
                
            except Exception as e:
                fail += 1
                error_name = type(e).__name__
                errors_detail.append(f"{chat_title}: {error_name}")
                logger.error(f"GBAN: Error in {chat_id}: {e}")
                
            if (idx + 1) % 20 == 0:
                await proses.edit(
                    f"{em.proses}<b>Progress: {idx + 1}/{len(admin_chats)}</b>\n"
                    f"<b>{em.sukses}Success: {done} | {em.gagal}Failed: {fail} | Skipped: {skipped}</b>",
                    reply_markup=cancel_btn
                )
                await asyncio.sleep(0.5)
                
    finally:
        task.end_task(task_id)

    try:
        await dB.add_to_var(client.me.id, "GBANNED", user_id)
        await client.block_user(user_id)
        
        try:
            solve = await client.resolve_peer(user_id)
            await client.invoke(DeleteHistory(peer=(solve), max_id=0, revoke=True))
        except Exception as e:
            logger.warning(f"Could not delete history with {user_id}: {e}")
            
    except Exception as e:
        logger.error(f"Error finalizing gban: {e}")
    
    error_summary = ""
    if errors_detail[:5]:
        error_summary = f"\n<b>Sample errors:</b>\n<code>" + "\n".join(errors_detail[:5]) + "</code>"
    
    teks = f"""
<blockquote><b>{em.warn}#GBANNED</b></blockquote>

<b>{em.sukses}Success: {done}</b>
<b>{em.gagal}Failed: {fail}</b>
<b>{em.msg}Skipped: {skipped}</b>
<b>{em.robot}Total Chats: {len(admin_chats)}</b>

<b>{em.proses}Type: {message.command[0]}</b>
<b>{em.robot}Task ID: <code>{task_id}</code></b>
<b>{em.profil}User: {mention}</b>
{error_summary}
"""
    await proses.delete()
    return await message.reply(teks)


@CMD.UBOT("ungban")
@CMD.FAKEDEV("ungban")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    proses_ = await em.get_costum_text()
    reply = message.reply_to_message
    proses = await message.reply(f"<b>{em.proses}{proses_[4]}</b>")
    
    try:
        target = reply.from_user.id if reply else message.text.split()[1]
    except (AttributeError, IndexError):
        return await proses.edit(
            f"{em.gagal}<b>You need to specify a user to ungban (either by reply or username/ID)!</b>"
        )
    
    task_id = task.start_task()
    prefiX = client.get_prefix(client.me.id)
    
    try:
        user = await client.get_users(target)
    except (PeerIdInvalid, KeyError, UsernameInvalid, UsernameNotOccupied):
        task.end_task(task_id)
        return await proses.edit(f"{em.gagal}<b>You need meet before interact!!</b>")
    
    mention = user.mention
    user_id = user.id
    
    db_gban = await dB.get_list_from_var(client.me.id, "GBANNED")
    if user_id not in db_gban:
        task.end_task(task_id)
        return await proses.edit(f"{em.gagal}<b>User has not gbanned</b>")
    
    await proses.edit(
        f"{em.proses}<b>Scanning chats for admin permissions...</b>\n"
        f"<i>Task ID: <code>{task_id}</code></i>"
    )
    
    admin_chats = await get_admin_chats_with_ban_rights(client)
    
    if not admin_chats:
        task.end_task(task_id)
        return await proses.edit(
            f"{em.gagal}<b>No chats found where you have ban permissions!</b>"
        )
    
    await proses.edit(
        f"{em.proses}<b>Found {len(admin_chats)} chats!</b>\n"
        f"<i>Starting ungban... Task ID: <code>{task_id}</code></i>\n"
        f"<i>Type <code>{prefiX[0]}cancel {task_id}</code> to cancel</i>"
    )
    
    done = 0
    fail = 0
    skipped = 0
    
    try:
        for idx, chat_info in enumerate(admin_chats):
            if not task.is_active(task_id):
                task.end_task(task_id)
                return await proses.edit(f"{em.gagal}UnGbanned cancelled at {idx}/{len(admin_chats)}.")
            
            chat_id = chat_info['id']
            chat_title = chat_info['title'][:20]
            
            try:
                await client.unban_chat_member(chat_id, user_id)
                done += 1
                logger.info(f"UNGBAN: Unbanned {user_id} from {chat_id} ({chat_title})")
                
                delay = random.uniform(0.3, 0.6)
                await asyncio.sleep(delay)
                
            except FloodWait as e:
                wait_time = e.value + random.uniform(1, 3)
                logger.warning(f"UNGBAN: FloodWait {e.value}s for {chat_id}")
                await asyncio.sleep(wait_time)
                
                try:
                    await client.unban_chat_member(chat_id, user_id)
                    done += 1
                except Exception:
                    fail += 1
                    
            except (ChannelInvalid, ChannelPrivate):
                skipped += 1
                
            except (ChatAdminRequired, UserAdminInvalid):
                skipped += 1
                
            except Exception as e:
                fail += 1
                logger.error(f"UNGBAN: Error in {chat_id}: {e}")
                
            if (idx + 1) % 20 == 0:
                await proses.edit(
                    f"{em.proses}<b>Progress: {idx + 1}/{len(admin_chats)}</b>\n"
                    f"<b>{em.sukses}Success: {done} | {em.gagal}Failed: {fail} | Skipped: {skipped}</b>",
                    reply_markup=cancel_btn
                )
                await asyncio.sleep(0.5)
                
    finally:
        task.end_task(task_id)

    try:
        await dB.remove_from_var(client.me.id, "GBANNED", user_id)
        await client.unblock_user(user_id)
    except Exception as e:
        logger.error(f"Error finalizing ungban: {e}")
    
    teks = f"""
<blockquote><b>{em.warn}#UNGBANNED</b></blockquote>

<b>{em.sukses}Success: {done}</b>
<b>{em.gagal}Failed: {fail}</b>
<b>{em.msg}Skipped: {skipped}</b>
<b>{em.robot}Total Chats: {len(admin_chats)}</b>

<b>{em.proses}Type: {message.command[0]}</b>
<b>{em.robot}Task ID: <code>{task_id}</code></b>
<b>{em.profil}User: {mention}</b>
"""
    await proses.delete()
    return await message.reply(teks)


@CMD.UBOT("gbanlist")
@CMD.FAKEDEV("gbanlist")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    proses_ = await em.get_costum_text()
    db_gban = await dB.get_list_from_var(client.me.id, "GBANNED")
    proses = await message.reply(f"<b>{em.proses}{proses_[4]}</b>")
    if not db_gban:
        return await proses.edit(f"{em.gagal}<b>There are no users yet!</b>")
    teks = f"    Users \n"
    for num, user in enumerate(db_gban, 1):
        teks += f"| {num}. {em.warn} {user}\n"
    try:
        await message.reply_text(teks)
    except Exception:
        await proses.edit(f"{em.proses}<b>Message too long, try to send document!</b>")
        with BytesIO(str.encode(teks)) as f:
            f.name = "gbanlist.tXt"
            await message.reply_document(
                document=f, caption="<b>Here list of users</b>"
            )
    return await proses.delete()


@CMD.UBOT("gmute")
@CMD.FAKEDEV("gmute")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    proses_ = await em.get_costum_text()
    reply = message.reply_to_message
    proses = await message.reply(f"<b>{em.proses}{proses_[4]}</b>")
    try:
        target = reply.from_user.id if reply else message.text.split()[1]
    except (AttributeError, IndexError):
        return await proses.edit(
            f"{em.gagal}<b>You need to specify a user to gmute (either by reply or username/ID)!</b>"
        )
    task_id = task.start_task()
    prefiX = client.get_prefix(client.me.id)

    try:
        user = await client.get_users(target)
    except (PeerIdInvalid, KeyError, UsernameInvalid, UsernameNotOccupied):
        return await proses.edit(f"{em.gagal}<b>You need meet before interact!!</b>")

    mention = user.mention
    user_id = user.id
    if user_id == client.me.id:
        return await proses.edit(f"{em.gagal}<b>Go to the heal now!!</b>")
    if user_id in DEVS:
        try:
            await client.send_message(
                user_id, "<b>I try to do global mute your account!!</b>"
            )
            return await proses.edit(
                f"{em.gagal}<b>User: {user_id}|{mention} is a developer!!</b>"
            )
        except Exception:
            pass
    cancel_btn = InlineKeyboardMarkup([[
        InlineKeyboardButton("❌ Cancel", callback_data=f"cancel_gmute_{task_id}")
    ]])
    TASK_STORAGE[f"gmute_{task_id}"] = message.from_user.id
    await proses.edit(
        f"{em.proses}<i>Task gmute running #<code>{task_id}</code>.</i>",
        reply_markup=cancel_btn
    )
    done = 0
    fail = 0
    chats = await client.get_chat_id("group")
    db_gmute = await dB.get_list_from_var(client.me.id, "GMUTE")
    
    # Check once before loop
    if user_id in db_gmute:
        await proses.edit(f"{em.gagal}<b>User already gmuted</b>")
        return
    
    try:
        for chat in chats:
            if not task.is_active(task_id):
                return await proses.edit(f"{em.gagal}Gmuted cancelled.")
            try:
                await client.restrict_chat_member(chat, user_id, ChatPermissions())
                done += 1
                await asyncio.sleep(0.1)
            except FloodWait as e:
                await asyncio.sleep(int(e.value))
                try:
                    await client.restrict_chat_member(chat, user_id, ChatPermissions())
                    done += 1
                except Exception:
                    fail += 1
                await asyncio.sleep(0.1)
            except Exception:
                fail += 1
                await asyncio.sleep(0.1)
    finally:
        task.end_task(task_id)

    await dB.add_to_var(client.me.id, "GMUTE", user_id)
    teks = f"""
<blockquote><b>{em.warn}#GMUTED</b>
<b>{em.sukses}Success: {done}</b>
<b>{em.gagal}Failed: {fail}</b>
<b>{em.msg}Type: {message.command[0]}</b>
<b>{em.robot}Task ID: `{task_id}`</b>
<b>{em.profil}User: {mention}</b>
"""
    await proses.delete()
    return await message.reply(teks)


@CMD.UBOT("ungmute")
@CMD.FAKEDEV("ungmute")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    proses_ = await em.get_costum_text()
    reply = message.reply_to_message
    proses = await message.reply(f"<b>{em.proses}{proses_[4]}</b>")
    try:
        target = reply.from_user.id if reply else message.text.split()[1]
    except (AttributeError, IndexError):
        return await proses.edit(
            f"{em.gagal}<b>You need to specify a user to ungmute (either by reply or username/ID)!</b>"
        )
    task_id = task.start_task()
    prefiX = client.get_prefix(client.me.id)

    try:
        user = await client.get_users(target)
    except (PeerIdInvalid, KeyError, UsernameInvalid, UsernameNotOccupied):
        return await proses.edit(f"{em.gagal}<b>You need meet before interact!!</b>")
    mention = user.mention
    user_id = user.id
    await proses.edit(
        f"{em.proses}<i>Task ungmute running #<code>{task_id}</code>. "
        f"Type <code>{prefiX[0]}cancel {task_id}</code> to cancel ungmuted!</i>"
    )
    done = 0
    fail = 0
    chats = await client.get_chat_id("group")
    db_gmute = await dB.get_list_from_var(client.me.id, "GMUTE")
    
    # Check once before loop
    if user_id not in db_gmute:
        await proses.edit(f"{em.gagal}<b>User has not gmuted</b>")
        return
    
    try:
        for chat in chats:
            if not task.is_active(task_id):
                return await proses.edit(f"{em.gagal}Ungmuted cancelled.")
            try:
                await client.unban_chat_member(chat, user_id)
                done += 1
                await asyncio.sleep(0.1)
            except FloodWait as e:
                await asyncio.sleep(int(e.value))
                try:
                    await client.unban_chat_member(chat, user_id)
                    done += 1
                except Exception:
                    fail += 1
                await asyncio.sleep(0.1)
            except Exception:
                fail += 1
                await asyncio.sleep(0.1)
    finally:
        task.end_task(task_id)

    await dB.remove_from_var(client.me.id, "GMUTE", user_id)
    teks = f"""
<blockquote><b>{em.warn}#UNGMUTED</b>
<b>{em.sukses}Success: {done}</b>
<b>{em.gagal}Failed: {fail}</b>
<b>{em.msg}Type: {message.command[0]}</b>
<b>{em.robot}Task ID: `{task_id}`</b>
<b>{em.profil}User: {mention}</b>
"""
    await proses.delete()
    return await message.reply(teks)


@CMD.UBOT("gmutelist")
@CMD.FAKEDEV("gmutelist")
async def _(client, message):
    em = Emoji(client)
    await em.get()
    proses_ = await em.get_costum_text()
    db_gban = await dB.get_list_from_var(client.me.id, "GMUTE")
    proses = await message.reply(f"<b>{em.proses}{proses_[4]}</b>")
    if not db_gban:
        return await proses.edit(f"{em.gagal}<b>There are no users yet!</b>")
    teks = f"    Users \n"
    for num, user in enumerate(db_gban, 1):
        teks += f"| {num}. {em.warn} {user}\n"
    try:
        await message.reply_text(teks)
    except Exception:
        await proses.edit(f"{em.proses}<b>Message too long, try to send document!</b>")
        with BytesIO(str.encode(teks)) as f:
            f.name = "gmutelist.tXt"
            await message.reply_document(
                document=f, caption="<b>Here list of users</b>"
            )
    return await proses.delete()
