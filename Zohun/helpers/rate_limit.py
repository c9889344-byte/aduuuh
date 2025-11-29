import asyncio
import time
from Zohun.logger import logger

_callback_cooldowns = {}
_callback_locks = {}
COOLDOWN_TIME = 0.8


def get_callback_lock(user_id: int, message_id: int):
    """Get or create an asyncio lock for a specific user+message combination."""
    key = f"{user_id}:{message_id}"
    if key not in _callback_locks:
        _callback_locks[key] = asyncio.Lock()
    return _callback_locks[key]


def check_cooldown(user_id: int, message_id: int = 0, cooldown: float = COOLDOWN_TIME) -> bool:
    """
    Check if user is in cooldown. Returns True if can proceed, False if should wait.
    
    Args:
        user_id: User's telegram ID
        message_id: Message ID (optional, 0 for global user cooldown)
        cooldown: Cooldown time in seconds
    """
    key = f"{user_id}:{message_id}"
    current_time = time.time()
    
    if key in _callback_cooldowns:
        last_time = _callback_cooldowns[key]
        if current_time - last_time < cooldown:
            return False
    
    _callback_cooldowns[key] = current_time
    cleanup_old_cooldowns(current_time)
    
    return True


def cleanup_old_cooldowns(current_time: float = None):
    """Remove expired cooldown entries to prevent memory leak."""
    if current_time is None:
        current_time = time.time()
    
    if len(_callback_cooldowns) > 500:
        expired_keys = [k for k, v in _callback_cooldowns.items() if current_time - v > 30]
        for k in expired_keys:
            _callback_cooldowns.pop(k, None)
            _callback_locks.pop(k, None)


async def rate_limited_callback(callback_query, handler_func, *args, **kwargs):
    """
    Wrapper for callback handlers with rate limiting.
    
    Args:
        callback_query: The callback query object
        handler_func: The async function to call
        *args, **kwargs: Arguments to pass to handler_func
    """
    user_id = callback_query.from_user.id
    message_id = callback_query.message.id if callback_query.message else 0
    
    if not check_cooldown(user_id, message_id):
        try:
            await callback_query.answer("Tunggu sebentar...", show_alert=False)
        except Exception:
            pass
        return None
    
    lock = get_callback_lock(user_id, message_id)
    
    try:
        async with asyncio.timeout(8):
            async with lock:
                return await handler_func(callback_query, *args, **kwargs)
    except asyncio.TimeoutError:
        logger.warning(f"Callback timeout for user {user_id}")
        try:
            await callback_query.answer("Timeout, silakan coba lagi.", show_alert=False)
        except Exception:
            pass
        return None
    except Exception as e:
        logger.error(f"Error in rate_limited_callback: {e}")
        return None


async def safe_answer(callback_query, text: str = None, show_alert: bool = False):
    """Safely answer a callback query, ignoring errors."""
    try:
        if text:
            await callback_query.answer(text, show_alert=show_alert)
        else:
            await callback_query.answer()
    except Exception:
        pass


async def safe_edit(callback_query, text: str = None, reply_markup=None, **kwargs):
    """Safely edit a message from callback query."""
    from hydrogram.errors import MessageNotModified, MessageIdInvalid, FloodWait
    
    try:
        if text:
            return await callback_query.edit_message_text(text, reply_markup=reply_markup, **kwargs)
        elif reply_markup:
            return await callback_query.edit_message_reply_markup(reply_markup)
    except MessageNotModified:
        return None
    except MessageIdInvalid:
        logger.warning(f"Message ID invalid for user {callback_query.from_user.id}")
        await safe_answer(callback_query, "Pesan sudah tidak valid.", show_alert=True)
        return None
    except FloodWait as e:
        logger.warning(f"FloodWait {e.value}s for user {callback_query.from_user.id}")
        await safe_answer(callback_query, f"Mohon tunggu {e.value} detik...", show_alert=True)
        await asyncio.sleep(min(e.value, 5))
        return None
    except Exception as e:
        logger.error(f"Error editing message: {e}")
        return None


async def safe_delete(callback_query):
    """Safely delete a message from callback query."""
    try:
        if callback_query.message:
            await callback_query.message.delete()
    except Exception as e:
        logger.warning(f"Error deleting message: {e}")
