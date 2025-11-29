import re
import asyncio

from async_timeout import timeout as async_timeout_func
from hydrogram import enums
from hydrogram.errors import FloodWait, MessageIdInvalid, MessageNotModified
from hydrogram.types import InlineKeyboardMarkup

from config import BOT_NAME, HELPABLE
from Zohun import zohun
from Zohun.database import dB, state
from Zohun.helpers import CMD, paginate_modules
from Zohun.helpers.buttons import ikb
from Zohun.helpers.rate_limit import check_cooldown, get_callback_lock, safe_answer
from Zohun.logger import logger


async def safe_edit_message(callback_query, costum_cq, costum_text, content, reply_markup, parse_mode=None):
    """Safely edit a message with proper error handling and rate limiting."""
    user_id = callback_query.from_user.id
    message_id = callback_query.message.id if callback_query.message else 0
    
    if not check_cooldown(user_id, message_id):
        await safe_answer(callback_query, "Tunggu sebentar...")
        return None
    
    lock = get_callback_lock(user_id, message_id)
    
    try:
        async with async_timeout_func(30):
            async with lock:
                try:
                    kwargs = {costum_text: content, "reply_markup": reply_markup}
                    if parse_mode:
                        kwargs["parse_mode"] = parse_mode
                    return await costum_cq(**kwargs)
                except MessageIdInvalid:
                    logger.warning(f"Message ID invalid for user {user_id}")
                    await safe_answer(callback_query, "Pesan sudah tidak valid. Silakan gunakan perintah .help lagi.", True)
                    return None
                except MessageNotModified:
                    return None
                except FloodWait as e:
                    logger.warning(f"FloodWait {e.value}s for user {user_id}")
                    await safe_answer(callback_query, f"Mohon tunggu {e.value} detik...", True)
                    await asyncio.sleep(min(e.value, 5))
                    return None
                except Exception as e:
                    logger.error(f"Error editing message: {e}")
                    await safe_answer(callback_query, "Terjadi kesalahan. Silakan coba lagi.", True)
                    return None
    except asyncio.TimeoutError:
        logger.warning(f"Timeout in safe_edit_message for user {user_id}")
        await safe_answer(callback_query, "Timeout, coba lagi.")
        return None


async def cek_plugins(client, message):
    user_id = message.from_user.id
    prefix = zohun.get_prefix(user_id)
    text_help = (
        await dB.get_var(user_id, "text_help") or f"<blockquote>☛<b><a href=https://t.me/ZonaHunterNew>    𝐙𝐎𝐍𝐀 𝐇𝐔𝐍𝐓𝐄𝐑    </a></b>☚</blockquote>"
    )
    full = f"<b>Owner:</b> <a href=tg://user?id={message.from_user.id}>{message.from_user.first_name} {message.from_user.last_name or '' }</a>"
    msg = """<b>
    Inline Help 
 Prefixes: <code>{}</code>
 Plugins: <code>{}</code>
 {} </b>
<blockquote>{}</blockquote>""".format(
        " ".join(prefix), len(HELPABLE), full, text_help
    )
    return await message.reply_text(
        msg, reply_markup=InlineKeyboardMarkup(paginate_modules(0, HELPABLE, "help"))
    )


top_text = """
<b>Inline Help
    Prefixes: <code>{}</code>
    Plugins: <code>{}</code>
    {}</b>
<blockquote>{}</blockquote>"""

text_markdown = "**To view markdown format please click on the button below.**"
text_formatting = """
> **Markdown Formatting**
> Anda dapat memformat pesan Anda menggunakan **tebal**, _miring_, --garis bawah--, ~~coret~~, dan banyak lagi.
>
> `<code>kata kode</code>`: Tanda kutip terbalik digunakan buat font monospace. Ditampilkan sebagai: `kata kode`.
>
> `<i>miring</i>`: Garis bawah digunakan buat font miring. Ditampilkan sebagai: __kata miring__.
>
> `<b>tebal</b>`: Asterisk digunakan buat font tebal. Ditampilkan sebagai: **kata tebal**.
>
> `<u>garis bawah</u>`: Buat membuat teks --garis bawah--.
>
> `<strike>coret</strike>`: Tilda digunakan buat strikethrough. Ditampilkan sebagai: ~~coret~~.
>
> `<spoiler>spoiler</spoiler>`: Garis vertikal ganda digunakan buat spoiler. Ditampilkan sebagai: ||spoiler||.
>
> `[hyperlink](contoh)`: Ini adalah pemformatan yang digunakan buat hyperlink.
>
> `<blockquote>teks quote</blockquote>`: Ini adalah pemformatan untuk > teks quote >
>
> `Hallo Disini [Tombol 1|https://link.com]` : Ini adalah pemformatan yang digunakan membuat tombol.
> `Halo Disini [Tombol 1|t.me/WarungRimNew][Tombol 2|t.me/ZonaHunterNew|same]` : Ini akan membuat tombol berdampingan.
>
> Anda juga bisa membuat tombol callback_data dengan diawal tanda `cb_`
> Jika ingin membuat copy text gunakan Halo Disini `[Click To Copy|copy:1234]`
> Contoh callback `Halo Disini [Tombol 1|data][Tombol 2|data|same]`
"""

text_fillings = "<blockquote><b>Fillings</b>\n\nAnda juga dapat menyesuaikan isi pesan Anda dengan data kontekstual. Misalnya, Anda bisa menyebut nama pengguna dalam pesan selamat datang, atau menyebutnya dalam filter!\n\n<b>Isian yang didukung:</b>\n\n<code>{first}</code>: Nama depan pengguna.\n<code>{last}</code>: Nama belakang pengguna.\n<code>{fullname}</code>: Nama lengkap pengguna.\n<code>{username}</code>: Nama pengguna pengguna. Jika mereka tidak memiliki satu, akan menyebutkan pengguna tersebut.\n<code>{mention}</code>: Menyebutkan pengguna dengan nama depan mereka.\n<code>{id}</code>: ID pengguna.\n<code>{date}</code>: Tanggal, <code>{day}</code>: hari, <code>{month}</code>: bulan, <code>{year}</code>: tahun, <code>{hour}</code>: jam, <code>{minute}</code>: menit.</blockquote>"


@CMD.CALLBACK("^markdown")
async def _(client, callback_query):
    await callback_query.answer()
    data = callback_query.data.split("_")[1]
    user_id = callback_query.from_user.id
    cekpic = await dB.get_var(user_id, "HELP_LOGO")
    costum_cq = (
        callback_query.edit_message_caption
        if cekpic
        else callback_query.edit_message_text
    )
    costum_text = "caption" if cekpic else "text"
    prev_page_num = state.get(user_id, "prev_page_num") or 0
    
    if data == "format":
        button = ikb(
            [
                [
                    ("Formatting", "markdown_format", "callback_data"),
                    ("Fillings", "markdown_fillings", "callback_data"),
                ],
                [
                    ("⇱ Back", f"help_back({prev_page_num})"),
                ],
            ]
        )
        return await safe_edit_message(
            callback_query, costum_cq, costum_text,
            text_formatting, button, enums.ParseMode.MARKDOWN
        )
    elif data == "fillings":
        button = ikb(
            [
                [
                    ("Formatting", "markdown_format", "callback_data"),
                    ("Fillings", "markdown_fillings", "callback_data"),
                ],
                [
                    ("⇱ Back", f"help_back({prev_page_num})"),
                ],
            ]
        )
        return await safe_edit_message(
            callback_query, costum_cq, costum_text,
            text_fillings, button, enums.ParseMode.MARKDOWN
        )


@CMD.CALLBACK("help_(.*?)")
async def _(client, callback_query):
    await callback_query.answer()
    mod_match = re.match(r"help_module\((.+?),(.+?)\)", callback_query.data)
    prev_match = re.match(r"help_prev\((.+?)\)", callback_query.data)
    next_match = re.match(r"help_next\((.+?)\)", callback_query.data)
    back_match = re.match(r"help_back\((\d+)\)", callback_query.data)
    create_match = re.match(r"help_create", callback_query.data)
    user_id = callback_query.from_user.id
    prefix = zohun.get_prefix(user_id)
    x_ = next(iter(prefix))
    full = f"<b>Owner:</b> <a href=tg://user?id={callback_query.from_user.id}>{callback_query.from_user.first_name} {callback_query.from_user.last_name or ''}</a>"
    cekpic = await dB.get_var(user_id, "HELP_LOGO")
    text_help = (
        await dB.get_var(user_id, "text_help") or f"<blockquote>☛<b><a href=https://t.me/ZonaHunterNew>    𝐙𝐎𝐍𝐀 𝐇𝐔𝐍𝐓𝐄𝐑    </a></b>☚</blockquote>"
    )
    text_help2 = f"<blockquote>☛<b><a href=https://t.me/ZonaHunterNew>    𝐙𝐎𝐍𝐀 𝐇𝐔𝐍𝐓𝐄𝐑    </a></b>☚</blockquote>"
    costum_cq = (
        callback_query.edit_message_caption
        if cekpic
        else callback_query.edit_message_text
    )
    costum_text = "caption" if cekpic else "text"
    
    if mod_match:
        module = mod_match.group(1)
        logger.info(f"line 48: {module}")
        prev_page_num = int(mod_match.group(2))
        state.set(user_id, "prev_page_num", prev_page_num)
        
        try:
            bot_text = f"{HELPABLE[module].__HELP__}".format(x_, text_help2)
        except KeyError:
            return await callback_query.answer("Module tidak ditemukan.", show_alert=True)
        
        if "markdown" in bot_text:
            button_ = ikb(
                [
                    [
                        ("Formatting", "markdown_format", "callback_data"),
                        ("Fillings", "markdown_fillings", "callback_data"),
                    ],
                    [
                        ("⇱ Back", f"help_back({prev_page_num})"),
                    ],
                ]
            )
            return await safe_edit_message(
                callback_query, costum_cq, costum_text,
                text_markdown, button_
            )
        else:
            button = ikb(
                [
                    [
                        ("⇱ Back", f"help_back({prev_page_num})", "callback_data"),
                    ]
                ]
            )
            return await safe_edit_message(
                callback_query, costum_cq, costum_text,
                bot_text, button
            )

    elif prev_match:
        curr_page = int(prev_match.group(1))
        content = top_text.format(" ".join(prefix), len(HELPABLE), full, text_help)
        reply_markup = InlineKeyboardMarkup(paginate_modules(curr_page, HELPABLE, "help"))
        return await safe_edit_message(
            callback_query, costum_cq, costum_text,
            content, reply_markup
        )
        
    elif next_match:
        next_page = int(next_match.group(1))
        content = top_text.format(" ".join(prefix), len(HELPABLE), full, text_help)
        reply_markup = InlineKeyboardMarkup(paginate_modules(next_page, HELPABLE, "help"))
        return await safe_edit_message(
            callback_query, costum_cq, costum_text,
            content, reply_markup
        )
        
    elif back_match:
        prev_page_num = int(back_match.group(1))
        content = top_text.format(" ".join(prefix), len(HELPABLE), full, text_help)
        reply_markup = InlineKeyboardMarkup(paginate_modules(prev_page_num, HELPABLE, "help"))
        return await safe_edit_message(
            callback_query, costum_cq, costum_text,
            content, reply_markup
        )
        
    elif create_match:
        content = top_text.format(" ".join(prefix), len(HELPABLE), full, text_help)
        reply_markup = InlineKeyboardMarkup(paginate_modules(0, HELPABLE, "help"))
        return await safe_edit_message(
            callback_query, costum_cq, costum_text,
            content, reply_markup
        )
