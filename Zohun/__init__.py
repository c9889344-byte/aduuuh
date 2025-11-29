import importlib
import os
import re

from hydrogram import filters
from hydrogram.handlers import (CallbackQueryHandler, DeletedMessagesHandler,
                               DisconnectHandler, EditedMessageHandler,
                               MessageHandler, UserStatusHandler)
from hydrogram.types import BotCommand
from pytgcalls import PyTgCalls
from pytgcalls import filters as fl

from config import (AKSES_DEPLOY, API_HASH, API_ID, BOT_ID, BOT_NAME,
                    BOT_TOKEN, HELPABLE, OWNER_ID, SUDO_OWNERS)
from Zohun.clients import BaseClient
from Zohun.database import dB
from Zohun.logger import logger
from plugins import PLUGINS

if not os.path.exists("downloads"):
    os.makedirs("downloads")


list_error = []


class UserBot(BaseClient):
    __module__ = "hydrogram.client"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.device_model = BOT_NAME
        self.group_call = PyTgCalls(self)

    def on_message(self, filters=None, group=-1):
        def decorator(func):
            for ub in self._ubot:
                ub.add_handler(MessageHandler(func, filters), group)
            return func

        return decorator

    def on_edited_message(self, filters=None, group=-1):
        def decorator(func):
            for ub in self._ubot:
                ub.add_handler(EditedMessageHandler(func, filters), group)
            return func

        return decorator

    def on_deleted_messages(self, filters=None, group=-1):
        def decorator(func):
            for ub in self._ubot:
                ub.add_handler(DeletedMessagesHandler(func, filters), group)
            return func

        return decorator

    def on_disconnect(self):
        def decorator(func):
            for ub in self._ubot:
                ub.add_handler(DisconnectHandler(func))
            return func

        return decorator

    def group_call_ends(self):
        def decorator(func):
            for ub in self._ubot:
                ub.group_call.on_update(fl.stream_end)(func)
            return func

        return decorator

    def on_user_status(self, filters=None, group=-1):
        def decorator(func):
            for ub in self._ubot:
                ub.add_handler(UserStatusHandler(func, filters), group)
            return func

        return decorator

    def _extract_commands_from_filter(self, filter_obj, visited=None):
        if visited is None:
            visited = set()
        obj_id = id(filter_obj)
        if obj_id in visited:
            return []
        visited.add(obj_id)
        
        commands = []
        if hasattr(filter_obj, 'commands') and filter_obj.commands:
            commands.extend(filter_obj.commands)
        if hasattr(filter_obj, 'base') and filter_obj.base is not None:
            commands.extend(self._extract_commands_from_filter(filter_obj.base, visited))
        if hasattr(filter_obj, 'other') and filter_obj.other is not None:
            commands.extend(self._extract_commands_from_filter(filter_obj.other, visited))
        return list(set(commands))

    def user_prefix(self, cmd):
        if isinstance(cmd, str):
            commands_list = cmd.split("|")
        elif hasattr(cmd, 'commands') and cmd.commands:
            commands_list = list(cmd.commands)
        elif hasattr(cmd, 'base') or hasattr(cmd, 'other'):
            commands_list = self._extract_commands_from_filter(cmd)
        else:
            logger.warning(f"user_prefix received unsupported type: {type(cmd)}")
            commands_list = []
        
        commands_list = [c for c in commands_list if c]
        if not commands_list:
            logger.warning("user_prefix: No valid commands found, returning always-false filter")
            return filters.create(lambda _, __, ___: False)
        command_re = re.compile(r"([\"'])(.*?)(?<!\\)\1|(\S+)")

        async def func(_, client, message):
            if message.text:
                text = message.text.strip().encode("utf-8").decode("utf-8")
                username = client.me.username or ""
                prefixes = self.get_prefix(client.me.id)

                if not text:
                    return False

                for prefix in prefixes:
                    if not text.startswith(prefix):
                        continue

                    without_prefix = text[len(prefix) :]

                    for command in commands_list:
                        if not re.match(
                            rf"^(?:{command}(?:@?{username})?)(?:\s|$)",
                            without_prefix,
                            flags=re.IGNORECASE | re.UNICODE,
                        ):
                            continue

                        without_command = re.sub(
                            rf"{command}(?:@?{username})?\s?",
                            "",
                            without_prefix,
                            count=1,
                            flags=re.IGNORECASE | re.UNICODE,
                        )
                        message.command = [command] + [
                            re.sub(r"\\([\"'])", r"\1", m.group(2) or m.group(3) or "")
                            for m in command_re.finditer(without_command)
                        ]

                        return True

                return False

        return filters.create(func)

    async def start(self):
        await super().start()
        await self.group_call.start()
        prefixes = await dB.get_pref(self.me.id)
        if prefixes:
            # Ensure prefixes is always a list, not a string
            if isinstance(prefixes, str):
                self._prefix[self.me.id] = [prefixes]
            elif isinstance(prefixes, list):
                self._prefix[self.me.id] = prefixes
            else:
                self._prefix[self.me.id] = [".", ",", "?", "+", "!"]
        else:
            self._prefix[self.me.id] = [".", ",", "?", "+", "!"]
        self._ubot.append(self)
        self._get_my_id.append(self.me.id)
        logger.info(f"Starting Userbot {self.me.id}|@{self.me.username}")


class Bot(BaseClient):
    def __init__(self, **kwargs):
        super().__init__(
            name="Bot",
            api_id=API_ID,
            api_hash=API_HASH,
            bot_token=BOT_TOKEN,
            device_model=BOT_NAME,
            plugins=dict(root="assistant"),
            **kwargs,
        )

    def on_message(self, filters=None, group=-1):
        def decorator(function):
            self.add_handler(MessageHandler(function, filters), group)
            return function

        return decorator

    def on_callback_query(self, filters=None, group=-1):
        def decorator(function):
            self.add_handler(CallbackQueryHandler(function, filters), group)
            return function

        return decorator

    async def add_reseller(self):
        for user in SUDO_OWNERS:
            if user not in await dB.get_list_from_var(BOT_ID, "SELLER"):
                await dB.add_to_var(BOT_ID, "SELLER", user)
        if OWNER_ID not in await dB.get_list_from_var(BOT_ID, "SELLER"):
            await dB.add_to_var(BOT_ID, "SELLER", OWNER_ID)
        for user in await dB.get_list_from_var(BOT_ID, "SELLER"):
            if user not in AKSES_DEPLOY:
                AKSES_DEPLOY.append(user)

    async def start(self):
        await super().start()
        self.id = self.me.id
        self.fullname = f"{self.me.first_name} {self.me.last_name or ''}"
        self.username = self.me.username
        self.mention = self.me.mention

        await self.set_bot_commands(
            [
                BotCommand("start", "Start the bot."),
                BotCommand("status", "Status account."),
                BotCommand("referral", "Information about Referral."),
                BotCommand("token", "Information about token."),
                BotCommand("close", "Close keyboard button."),
                BotCommand("restart", "Restart userbots."),
            ]
        )
        logger.info("🔄 Importing Modules")
        for modul in PLUGINS:
            imported_module = importlib.import_module(f"plugins.{modul}")
            module_name = getattr(imported_module, "__MODULES__", "").lower()
            # logger.info(f"Module name: {module_name}")
            if module_name:
                HELPABLE[module_name] = imported_module
        logger.info("✅ Successed Import All Modules")
        logger.info(f"🔥 {self.username} Bot Started 🔥")


zohun = UserBot(name="Clients")
bot = Bot()
