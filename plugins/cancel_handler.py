"""Cancel button handlers for long-running tasks (gban, gcast, bc)"""

import sys
from Zohun.helpers import CMD
from Zohun.logger import logger
from Zohun.helpers import task as task_module

__MODULES__ = "Cancel Handler"
__HELP__ = """<blockquote>Cancel Handler</blockquote>
Internal callback handler for cancelling tasks."""


def get_global_task_storage():
    """Get TASK_STORAGE from global.py plugin"""
    try:
        global_plugin = sys.modules.get('plugins.global')
        if global_plugin:
            return getattr(global_plugin, 'TASK_STORAGE', {})
    except Exception:
        pass
    return {}


def get_broadcast_task_storage():
    """Get TASK_STORAGE from broadcast.py plugin"""
    try:
        broadcast_plugin = sys.modules.get('plugins.broadcast')
        if broadcast_plugin:
            return getattr(broadcast_plugin, 'TASK_STORAGE', {})
    except Exception:
        pass
    return {}


@CMD.CALLBACK("^cancel_gban_")
async def cancel_gban_handler(client, callback_query):
    """Handle cancel button for gban tasks"""
    try:
        await callback_query.answer()
        task_id = callback_query.data.split("_")[-1]
        
        # Check authorization
        global_storage = get_global_task_storage()
        if global_storage.get(f"gban_{task_id}") != callback_query.from_user.id:
            return await callback_query.answer("Not authorized to cancel this task.", show_alert=True)
        
        # Cancel the task
        task_module.cancel_task(int(task_id))
        await callback_query.answer("✅ Global ban cancelled.", show_alert=False)
        logger.info(f"GBAN task {task_id} cancelled by user {callback_query.from_user.id}")
        
    except Exception as e:
        logger.error(f"Error in cancel_gban_handler: {e}")
        await callback_query.answer(f"Error: {str(e)}", show_alert=True)


@CMD.CALLBACK("^cancel_bc_")
async def cancel_bc_handler(client, callback_query):
    """Handle cancel button for broadcast tasks"""
    try:
        await callback_query.answer()
        task_id = callback_query.data.split("_")[-1]
        
        # Check authorization
        broadcast_storage = get_broadcast_task_storage()
        if broadcast_storage.get(f"bc_{task_id}") != callback_query.from_user.id:
            return await callback_query.answer("Not authorized to cancel this task.", show_alert=True)
        
        # Cancel the task
        task_module.cancel_task(int(task_id))
        await callback_query.answer("✅ Broadcast cancelled.", show_alert=False)
        logger.info(f"BC task {task_id} cancelled by user {callback_query.from_user.id}")
        
    except Exception as e:
        logger.error(f"Error in cancel_bc_handler: {e}")
        await callback_query.answer(f"Error: {str(e)}", show_alert=True)


@CMD.CALLBACK("^cancel_gcast_")
async def cancel_gcast_handler(client, callback_query):
    """Handle cancel button for gcast tasks"""
    try:
        await callback_query.answer()
        task_id = callback_query.data.split("_")[-1]
        
        # Check authorization
        broadcast_storage = get_broadcast_task_storage()
        if broadcast_storage.get(f"gcast_{task_id}") != callback_query.from_user.id:
            return await callback_query.answer("Not authorized to cancel this task.", show_alert=True)
        
        # Cancel the task
        task_module.cancel_task(int(task_id))
        await callback_query.answer("✅ Gcast cancelled.", show_alert=False)
        logger.info(f"GCAST task {task_id} cancelled by user {callback_query.from_user.id}")
        
    except Exception as e:
        logger.error(f"Error in cancel_gcast_handler: {e}")
        await callback_query.answer(f"Error: {str(e)}", show_alert=True)
