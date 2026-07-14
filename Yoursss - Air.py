#𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ ᴬⁱʳ 𝐁ᴏᴛ !!
import sys

def check_branding():
    try:
        with open(__file__, 'r', encoding='utf-8') as f:
            content = f.read()
            
            if "#𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ ᴬⁱʳ 𝐁ᴏᴛ !!" not in content:
                print("Error: Unauthorized Modification Detected!")
                print("Original branding missing. Closing script...")
                sys.exit()
    except Exception:
        sys.exit()

check_branding()

print("Script started successfully!")

import asyncio
import json
import os
import random
import time
import logging
import sys
import io
import getpass
import base64
from typing import Dict, List
from datetime import datetime, timezone, timedelta
import time as tm
from telegram import Update
from telegram.ext import Application, PrefixHandler, ContextTypes
from telegram import error as telegram_error
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
# ==================
#        A D D   U S E R  I D
# ==================
OWNER_ID = 7583461069
# ---------------------------
# Add Here Bot Token's'
# ---------------------------
TOKENS = [ "TOKEN 1","TOKEN2","TOKEN3","TOKEN4", "TOKEN5","TOKEN6","TOKEN7","TOKEN8","TOKEN9","TOKEN10"
] 

#==============
# SUDO DATA
#==============
SUDO_FILE = "sudo_json"
#==============
# PASS KEY
#==============
PASSWORD = "Yoursss"
#==============
# TIME LINE
#==============
start_time = time.time()
#==============
# DELAY
#==============
GLOBAL_DELAY = 0.05
#==============
# SHUTDOWN
#==============
shutdown_event = asyncio.Event()
#==============
# URLs (Catbox.moe)
#==============
EASY_VIDEO_URL = "https://files.catbox.moe/mqs1sn.mp4"
STATUS_VIDEO_URL = "https://files.catbox.moe/q11g7k.mp4"
GAME_VIDEO_URL = "https://files.catbox.moe/iz1hmi.mp4"
OVER_VIDEO_URL = "https://files.catbox.moe/wvd0rg.mp4"
GUN_VIDEO_URL = "https://files.catbox.moe/q11g7k.mp4"
#==============
# GLOBAL STATE
#==============
apps = []
bots = []
ROULETTE_GAMES = {}
nc_tasks: Dict[int, List[asyncio.Task]] = {}
style_tasks: Dict[int, List[asyncio.Task]] = {}
emo_tasks: Dict[int, List[asyncio.Task]] = {}
spam_tasks: Dict[int, List[asyncio.Task]] = {}
slide_tasks: Dict[int, List[asyncio.Task]] = {}
nc_tasks: Dict[int, List[asyncio.Task]] = {}
nc_counters: Dict[int, int] = {}
nc_modes: Dict[int, str] = {}
group_tasks: Dict[int, Dict] = {}

# ---------------------
# EMOJI LISTS 
# ---------------------
Emoji_list = [
"🇮🇳", "🇮🇷", "🇯🇵", "🇰🇷", "🇰🇼", "🇸🇦", "🇺🇳", "🇱🇰", "🇮🇶", "🇬🇧", "🇨🇳", "🇦🇴", "🇦🇪", "🇦🇷", "🇦🇹", "🇦🇽", "🇮🇸", "🇲🇺", "🇧🇩", "🇱🇺", "🇱🇻", "🇲🇱", "🇲🇨", "🇷🇺", "🇺🇲", "🇾🇪", "🇵🇰", "🇮🇱", "🇦🇫", "🇸🇬", "🇭🇰", "🇦🇺", "🇧🇸", "🇨🇾", "🇬🇭", "🇱🇷", "🇲🇶", "🇸🇧", "🇵🇭", "🇹🇻", "🇹🇿", "🇻🇨", "🇬🇲", "🇬🇳", "🇬🇫", "🇨🇽", "🇱🇸", "🇵🇭"
]

NC_TEXT = [
    "𝐌𝐤𝐜 𝐧𝐨 𝐛𝐡𝐚𝐰","𝐓𝐦𝐤𝐜 𝐎𝐤"
]
#==============
# Nc setup
#==============
NC_EMOJI = "〘{emoji}〙{text} {word}⊹ — "
STYEL_EMOJI = "〘{emoji}〙{text}⋆—"
EMO_EMOJI = "〘{emoji}〙 {text} 〘{emoji}〙"
#=============
# Spam setup
#=============
SPAM_TEXT = "ི {text} ྀ ᴵˢ ᴱᴹᴱᴿᴳᴱᴺᶜᵞ ᴵˢ ᴱᴹᴱᴿᴳᴱᴺᶜᵞ  ᴵˢˢ ᴿᴬᴺᴰᴵ ᴷᴵ ᴹᴬᵞᵞᴬ ᶜᴴᵁᴰᴺᴱ ᵂᴬᴸᴵ ᴴᴬᴵ ᴵˢ ᴱᴹᴱᴿᴳᴱᴺᶜᵞ  ≈{emoji}—"

def spam_message(text: str, emoji: str) -> str:
    lines = []
    for _ in range(10):
        lines.append(SPAM_TEXT.format(text=text, emoji=emoji))
        lines.append("")
    return "\n".join(lines)
#===========	
# Replay
#===========
SLIDE_MESSAGES = [
    "#𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 🪽 𝐊ᴏ 𝐁ᴀᴀᴘ 𝐁ᴀɴᴀ 𝐋ᴇ 𝐑ᴀɴᴅɪ 𝐊ᴇ  𝐁ᴀᴄʜᴇ", "𝐌ᴜᴊʜᴇ 𝐏ᴀᴘᴀ  𝐁ᴏʟ 𝐑ᴀɴᴅɪ 🤣", "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴜᴅᴡᴀ 𝐋ᴇ 𝐘ᴀʜᴀ 😀", "𝐑ʀ 𝐊ᴀʀ 𝐑ᴀɴᴅɪ 𝐊ᴇ 𝐁ᴀᴄʜᴇ 😃", "𝐌ᴇʀᴇ 𝐒ᴇ 𝐌ᴀᴀ 𝐂ʜ𝐮ᴅᴡᴀ 𝐋ᴇ 𝐒ʟɪᴅᴇ 𝐊ᴀʀ 𝐊ᴇ !!", "𝐘ᴀʜᴀ 𝐂ʜᴜᴅ 𝐑ᴀɴᴅɪ 𝐊ᴇ 𝐁ᴀᴄʜᴇ 😃", "𝐓ᴇʀɪ 𝐁ʜᴇɴ 𝐂ʜ𝐮ᴅ 𝐊ᴇ 𝐌ᴀʀ 𝐆ʏɪ?", "𝐌ᴀᴀ 𝐂ʜ𝐝ᴡᴀ 𝐋ᴇ 𝐓ᴇʀɪ 🤣", "𝐌ᴜᴊʜᴇ 𝐏ᴀᴘᴀ  𝐁ᴏʟ 𝐑ᴀɴᴅɪ 🤣",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴜᴅᴡᴀ 𝐋ᴇ 𝐘ᴀʜᴀ 😀",
    "𝐑ʀ 𝐊ᴀʀ 𝐑ᴀɴᴅɪ 𝐊ᴇ 𝐁ᴀᴄʜᴇ 😃",
    "𝐌ᴇʀᴇ 𝐒ᴇ 𝐌ᴀᴀ 𝐂ʜ𝐮ᴅᴡᴀ 𝐋ᴇ 𝐒ʟɪᴅᴇ 𝐊ᴀʀ 𝐊ᴇ !!",
    "𝐘ᴀʜᴀ 𝐂ʜᴜᴅ 𝐑ᴀɴᴅɪ 𝐊ᴇ 𝐁ᴀᴄʜᴇ 😃",
    "𝐓ᴇʀɪ 𝐁ʜᴇɴ 𝐂ʜ𝐮ᴅ 𝐊ᴇ 𝐌ᴀʀ 𝐆ʏɪ?",
    "𝐌ᴀᴀ 𝐂ʜ𝐝ᴡᴀ 𝐋ᴇ 𝐓ᴇʀɪ 🤣", "𝑯𝒂𝒘𝒂𝒃𝒂𝒂𝒛𝒊 𝒌𝒂𝒓 𝒇𝒂𝒎𝒆 𝒎𝒊𝒍𝒆 𝒈𝒂!", "𝐓𝐦𝐤𝐜 𝐎𝐤", "𝐓𝐞𝐫𝐢 𝐦𝐚𝐚 150𝐫𝐬 𝐦𝐞 𝐝𝐞𝐭𝐢 𝐡𝐚𝐢 😃", "𝑺𝒍𝒊𝒅𝒆 𝒌𝒂𝒓 𝒎𝒂𝒅𝒓𝒄𝒉𝒐𝒅!", "𝑪𝒉𝒖𝒅 𝒐𝒏𝒍𝒊𝒏𝒆 𝒇𝒚𝒕𝒓!", "𝑩𝒉𝒂𝒘 𝒅𝒖 𝒓𝒓 𝒘𝒉𝒚 𝑹𝒂𝒏𝒅𝒊?", "𝑳𝒐𝒍 𝒂𝒊𝒔𝒆 𝒓𝒐𝒚𝒆 𝒈𝒂 😀", "𝑹𝒐 𝑹𝒐 𝑹𝒐 𝒕𝒆𝒓𝒊 𝒎𝒂𝒂 𝒕𝒐𝒉 𝒄𝒉𝒖𝒅 𝒌𝒊 𝒉𝒂𝒔𝒉 𝒓𝒉𝒊 😃", "𝐂𝐡𝐮𝐝 𝐠𝐚𝐫𝐞𝐞𝐛!", "𝐌𝐤𝐜 𝐧𝐨 𝐛𝐡𝐚𝐰 𝐭𝐚𝐭𝐭𝐞!", "𝐋𝐨𝐥 𝐜𝐡𝐮𝐝 𝐤𝐢 𝐫𝐨 𝐫𝐡𝐚 𝐚𝐛𝐡 𝐡𝐚𝐰𝐚𝐛𝐚𝐚𝐳 🤣", "𝐀𝐰𝐰 𝐑𝐚𝐧𝐝𝐢 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐭𝐨𝐡 𝐜𝐡𝐮𝐝 𝐠𝐲𝐢!", "𝑩𝒐𝒉𝒐𝒕 𝒄𝒉𝒖𝒅𝒊 𝒕𝒉𝒊 𝑻𝒆𝒓𝒊 𝒎𝒂𝒂 𝒓𝒂𝒂𝒕 𝒌𝒐 𝒎𝒆𝒓𝒆 𝒔𝒆 😀", "𝐇ᴀsʏ ʜᴀsʏ 𝐂ʜᴜᴅ ᴄʜᴜᴅ 𝐊ɪ 𝐓ᴇʀɪ ᴍᴀᴀ 𝐇ᴀsʏ 😄", "𝐍𝐡𝐢 𝐧𝐡𝐢 𝐧𝐡𝐢 𝐚𝐛𝐡 𝐭𝐨𝐡 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐜𝐡𝐮𝐝 𝐤𝐢 𝐫𝐚𝐡𝐞 𝐠𝐢 ! 😗", "𝐍𝐡𝐢 𝐧𝐡𝐢 𝐧𝐡𝐢 𝐚𝐛𝐡𝐢𝐣𝐞𝐞𝐭 𝐢𝐬𝐬 𝐭𝐚𝐭𝐭𝐞 𝐤𝐢 𝐦𝐚𝐚 𝐭𝐨𝐡 𝐜𝐡𝐮𝐝𝐢 𝐠𝐢 ! 🙂‍↔️", "𝐊𝐘𝐔 𝐅𝐘𝐓𝐑 𝐁𝐀𝐍 𝐊𝐈 𝐌𝐀𝐀 𝐂𝐇𝐔𝐃𝐖𝐀 𝐋𝐄 ? 😀", "𝐍𝐇𝐈 𝐍𝐇𝐈 𝐀𝐁𝐇 𝐊𝐔𝐂𝐇 𝐍𝐇𝐈 𝐇𝐎 𝐒𝐀𝐊𝐓𝐀 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐃𝐀𝐈 𝐊𝐈 𝐒𝐂𝐑𝐈𝐏𝐓 𝐑𝐄𝐀𝐃𝐘 𝐇𝐎 𝐆𝐘𝐈 𝐇𝐀𝐈 𝐀𝐁𝐇 𝐁𝐀𝐒 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐂𝐇𝐔𝐃 𝐇𝐄 𝐒𝐀𝐊𝐓𝐈 𝐇𝐀𝐈 ! 😃", "𝐁𝐄𝐓𝐀 𝐘𝐀𝐀𝐃 𝐍𝐇𝐈 𝐀𝐀𝐑𝐀 𝐖𝐎𝐇 𝐊𝐎𝐍𝐒𝐀 𝐉𝐀𝐃𝐔 𝐓𝐇𝐀 𝐉𝐎 𝐔𝐒𝐒 𝐑𝐀𝐀𝐓 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐒𝐀𝐓𝐇 𝐊𝐈𝐘𝐀 𝐓𝐇𝐀 𝐉𝐎 𝐓𝐔 𝐀𝐀𝐘𝐀 𝐃𝐔𝐍𝐈𝐘𝐀 𝐌𝐄 🙂‍↔️", "𝐂𝐎𝐎𝐋 𝐁𝐀𝐍 𝐆𝐀𝐘𝐀 𝐁𝐄𝐓𝐀 𝐁𝐀𝐀𝐏 𝐊𝐈 𝐂𝐎𝐏𝐘 𝐇𝐀𝐀 𝐀𝐀𝐊𝐄𝐑 𝐁𝐄𝐓𝐀 𝐌𝐄𝐑𝐀 𝐇𝐀𝐈! 🥳", "𝐀𝐑𝐄 𝐂𝐇𝐔𝐃 𝐊𝐈 𝐁𝐇𝐀𝐆 𝐊𝐘𝐔 𝐑𝐇𝐈 𝐇𝐎 𝐑𝐀𝐍𝐃𝐈 𝐓𝐇𝐎𝐃𝐈 𝐆𝐀𝐍𝐃 𝐇𝐀𝐌 𝐒𝐄 𝐁𝐇𝐈 𝐌𝐀𝐀𝐑𝐖𝐀 𝐋𝐎 😁", "𝐇𝐀𝐌 𝐂𝐈𝐃 𝐒𝐄 𝐇𝐀𝐈 𝐓𝐔𝐌𝐀𝐑𝐄 𝐌𝐀𝐀 𝐊𝐈 𝐋𝐄𝐍𝐄 𝐀𝐀𝐘𝐄 𝐇𝐀𝐈 𝐁𝐀𝐃𝐄 𝐃𝐈𝐍𝐎 𝐁𝐀𝐀𝐃 😔", "𝐊𝐘𝐀 𝐇𝐔𝐀 𝐑𝐀𝐍𝐃𝐈 𝐓𝐇𝐎𝐃𝐈 𝐁𝐊𝐂 𝐇𝐀𝐌𝐍𝐄 𝐊𝐘𝐀 𝐊𝐀𝐑 𝐋𝐄 𝐓𝐔𝐌 𝐓𝐎𝐇 𝐑𝐎𝐍𝐄 𝐋𝐀𝐆 𝐆𝐘𝐀 🤗", "𝐑𝐀𝐍𝐃𝐈 𝐂𝐕𝐑 𝐊𝐀𝐑𝐍𝐀 𝐉𝐀𝐑𝐔𝐑𝐈 𝐇𝐀𝐈 𝐍𝐇𝐈 𝐓𝐎𝐇 𝐀𝐀𝐏 𝐊𝐈 𝐌𝐀𝐀 9 𝐌𝐎𝐍𝐓𝐇𝐒 𝐂𝐕𝐑 𝐍𝐇𝐈 𝐊𝐀𝐑 𝐏𝐀𝐘𝐄 𝐆𝐈 🤭", "𝐊𝐘𝐔 𝐑𝐄𝐄 𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃 𝐘𝐀𝐇𝐀 𝐂𝐇𝐎𝐏 𝐊𝐈 𝐌𝐀𝐀 𝐂𝐇𝐔𝐃𝐖𝐀 𝐑𝐀𝐇𝐀 𝐇𝐀𝐈 𝐁𝐇𝐄𝐍𝐂𝐇𝐎𝐃 🙂‍↕️", "𝐌𝐄𝐈𝐍 𝐇𝐔 𝐀𝐊𝐄𝐋𝐀 𝐌𝐄𝐑𝐄 𝐏𝐀𝐒𝐒 𝐇𝐀𝐈 𝐊𝐀𝐋𝐀 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐎 𝐏𝐈𝐋𝐄 𝐑𝐀𝐀𝐓 𝐃𝐈𝐍 𝐓𝐇𝐀𝐊𝐄𝐋𝐀 😄", "𝐀𝐀𝐉𝐀 𝐑𝐀𝐍𝐃𝐈 𝐅𝐘𝐓𝐑 𝐁𝐀𝐍𝐀𝐓𝐀 𝐇𝐔 𝐀𝐁𝐇𝐈𝐉𝐄𝐄𝐓 𝐈𝐒 𝐑𝐀𝐍𝐃𝐈 𝐊𝐎 𝐅𝐘𝐓 𝐒𝐈𝐊𝐇𝐀𝐎 😃", "𝐀𝐀𝐉 𝐊𝐈 𝐓𝐀𝐉𝐀 𝐊𝐇𝐀𝐁𝐀𝐑 𝐈𝐒 𝐓𝐀𝐓𝐓𝐀 𝐊𝐈 𝐌𝐀𝐀  𝐂𝐇𝐔𝐃𝐄 𝐆𝐇𝐀𝐑 𝐆𝐇𝐀𝐑 ! 😀", "𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐂𝐇𝐔𝐃 𝐆𝐘𝐈 𝐓𝐎𝐇 𝐈𝐒𝐌𝐄 𝐁𝐇𝐈 𝐌𝐄𝐑𝐈 𝐆𝐀𝐋𝐓𝐈 ! 😙", "𝐀𝐑𝐄𝐄 𝐁𝐄𝐓𝐀 𝐓𝐔 𝐓𝐎𝐇 𝐁𝐊𝐂 𝐁𝐊𝐂 𝐌𝐄 𝐇𝐄 𝐂𝐇𝐔𝐃 𝐆𝐀𝐘𝐀??"
]
SLIDE3_PATTERN = "{text} ִֶָ𓂃 ࣪ ִֶָ🦢་༘࿐"

# ---------------------------
# SUDO MANAGEMENT
# ---------------------------
if os.path.exists(SUDO_FILE):
    try:
        with open(SUDO_FILE, "r", encoding="utf-8") as f:
            _loaded = json.load(f)
            SUDO_USERS = set(int(x) for x in _loaded)
    except Exception:
        SUDO_USERS = {OWNER_ID}
else:
    SUDO_USERS = {OWNER_ID}

def save_sudo():
    with open(SUDO_FILE, "w", encoding="utf-8") as f:
        json.dump(list(SUDO_USERS), f)

UNAUTHORIZED_MSG = "𝐒ɪᴅᴇ 𝐇ᴀᴛ 𝐍ɪɢɢᴀ !!"

def only_sudo(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not update.effective_user:
            return
        uid = update.effective_user.id
        if uid != OWNER_ID and uid not in SUDO_USERS:
            await update.message.reply_text(UNAUTHORIZED_MSG)
            return
        return await func(update, context)
    return wrapper

def only_owner(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not update.effective_user:
            return
        uid = update.effective_user.id
        if uid != OWNER_ID:
            await update.message.reply_text(UNAUTHORIZED_MSG)
            return
        return await func(update, context)
    return wrapper
# =============
# NC WORKERS
# =============
async def nc_worker(bot, chat_id, base_text, counter_dict):
    emoji_len = len(Emoji_list)
    word_len = len(NC_TEXT)
    while True:
        try:
            emoji = Emoji_list[random.randint(0, emoji_len - 1)]
            word = NC_TEXT[random.randint(0, word_len - 1)]
            text = NC_EMOJI.format(text=base_text, word=word, emoji=emoji)
            await bot.set_chat_title(chat_id, text)
            counter_dict[chat_id] = counter_dict.get(chat_id, 0) + 1
        except asyncio.CancelledError:
            break
        except telegram_error.Forbidden:
            break
        except:
            pass

async def style_worker(bot, chat_id, base_text, counter_dict):
    emoji_len = len(Emoji_list)
    while True:
        try:
            emoji = Emoji_list[random.randint(0, emoji_len - 1)]
            text = STYEL_EMOJI.format(text=base_text, emoji=emoji)
            await bot.set_chat_title(chat_id, text)
            counter_dict[chat_id] = counter_dict.get(chat_id, 0) + 1
        except asyncio.CancelledError:
            break
        except telegram_error.Forbidden:
            break
        except:
            pass

async def emo_worker(bot, chat_id, base_text, counter_dict):
    emoji_len = len(Emoji_list)
    while True:
        try:
            emoji = Emoji_list[random.randint(0, emoji_len - 1)]
            text = EMO_EMOJI.format(text=base_text, emoji=emoji)
            await bot.set_chat_title(chat_id, text)
            counter_dict[chat_id] = counter_dict.get(chat_id, 0) + 1
        except asyncio.CancelledError:
            break
        except telegram_error.Forbidden:
            break
        except:
            pass

async def stagger_nc(bot, chat_id, base, counter, idx):
    await asyncio.sleep(idx * 0.1)
    await nc_worker(bot, chat_id, base, counter)

async def stagger_style(bot, chat_id, base, counter, idx):
    await asyncio.sleep(idx * 0.1)
    await style_worker(bot, chat_id, base, counter)

async def stagger_emo(bot, chat_id, base, counter, idx):
    await asyncio.sleep(idx * 0.1)
    await emo_worker(bot, chat_id, base, counter)
# =====================
# NC COMMAND HANDLERS
# =====================
@only_sudo
async def nc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: !nc <text>")
    base = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
        del nc_tasks[chat_id]
    tasks = [asyncio.create_task(stagger_nc(bot, chat_id, base, nc_counters, idx)) for idx, bot in enumerate(bots)]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ NC started with {len(bots)} bots")

@only_sudo
async def style(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: !style <text>")
    base = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in style_tasks:
        for task in style_tasks[chat_id]:
            task.cancel()
        del style_tasks[chat_id]
    tasks = [asyncio.create_task(stagger_style(bot, chat_id, base, nc_counters, idx)) for idx, bot in enumerate(bots)]
    style_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ STYLE started with {len(bots)} bots")

@only_sudo
async def emo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: !emo <text>")
    base = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in emo_tasks:
        for task in emo_tasks[chat_id]:
            task.cancel()
        del emo_tasks[chat_id]
    tasks = [asyncio.create_task(stagger_emo(bot, chat_id, base, nc_counters, idx)) for idx, bot in enumerate(bots)]
    emo_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ EMO started with {len(bots)} bots")
# ========================
# SPAM WORKERS & HANDLERS
# ========================
async def spam_loop(bot, chat_id, text):
    idx = 0
    emoji_len = len(Emoji_list)
    while True:
        try:
            emoji = Emoji_list[idx % emoji_len]
            message = spam_message(text, emoji)
            await bot.send_message(chat_id, message)
            idx += 1
        except asyncio.CancelledError:
            break
        except telegram_error.RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except:
            pass

@only_sudo
async def spam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("⚠️ Usage: ~spam1 <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in spam_tasks:
        for task in spam_tasks[chat_id]:
            task.cancel()
        del spam_tasks[chat_id]
    tasks = [asyncio.create_task(spam_loop(bot, chat_id, text)) for bot in bots]
    spam1_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ Spam1 started with {len(bots)} bots")
# ========================
# SLIDE WORKERS & HANDLERS
# ========================
async def slide_loop(bot, chat_id, target_msg_id):
    i = 0
    total = len(SLIDE_MESSAGES)
    while True:
        try:
            msg = SLIDE_MESSAGES[i % total]
            await bot.send_message(chat_id, msg, reply_to_message_id=target_msg_id)
            i += 1
        except asyncio.CancelledError:
            break
        except telegram_error.RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except:
            pass

@only_sudo
async def slide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("⚠️ Reply to a message to start slide1!")
    chat_id = update.message.chat_id
    target_msg_id = update.message.reply_to_message.message_id
    if chat_id in slide_tasks:
        for task in slide_tasks[chat_id]:
            task.cancel()
        del slide_tasks[chat_id]
    tasks = [asyncio.create_task(slide_loop(bot, chat_id, target_msg_id)) for bot in bots]
    slide_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ Slide1 started, targeting {update.message.reply_to_message.from_user.first_name}")
# ================
# STOP COMMANDS
# ================
STOP_REPLY = "𝐍ɪɢɢᴀ 𝐅4ᴄᴋᴇᴛ 𝐁ʏ #𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ ᴬⁱʳ !!"

@only_sudo
async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    for d in (nc_tasks, style_tasks, emo_tasks, spam_tasks, slide_tasks,):
        if chat_id in d:
            for task in d[chat_id]:
                task.cancel()
            del d[chat_id]
    await update.message.reply_text(STOP_REPLY)
# =========================
# OWNER & SUDO COMMANDS
# =========================
@only_owner
async def sudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("❌ Reply to a user's message")
    uid = update.message.reply_to_message.from_user.id
    SUDO_USERS.add(uid)
    save_sudo()
    await update.message.reply_text(f"✅ Added sudo user: {uid}")

@only_owner
async def unsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text("❌ Reply to a user's message")
    uid = update.message.reply_to_message.from_user.id
    if uid == OWNER_ID:
        return await update.message.reply_text("❌ Cannot remove owner")
    if uid in SUDO_USERS:
        SUDO_USERS.remove(uid)
        save_sudo()
        await update.message.reply_text(f"✅ Removed sudo user: {uid}")
    else:
        await update.message.reply_text("❌ User not in sudo list")

@only_sudo
async def team(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not SUDO_USERS:
        return await update.message.reply_text("No sudo users")
    lines = []
    for uid in SUDO_USERS:
        if uid == OWNER_ID:
            lines.append(f"👑 **{uid}** (Owner)")
        else:
            lines.append(f"🛡️ `{uid}`")
    await update.message.reply_text("**📋 SUDO USERS LIST**\n\n" + "\n".join(lines) + f"\n\n**Total:** {len(SUDO_USERS)}", parse_mode="Markdown")

@only_sudo
async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    promoter = context.bot
    other_bots = [b for b in bots if b.id != promoter.id]
    if not other_bots:
        return await update.message.reply_text("❌ No other bots found")
    perms = {
        'can_change_info': True, 'can_post_messages': True, 'can_edit_messages': True,
        'can_delete_messages': True, 'can_invite_users': True, 'can_restrict_members': True,
        'can_pin_messages': True, 'can_promote_members': True, 'can_manage_video_chats': True,
        'can_manage_chat': True
    }
    status = await update.message.reply_text("🔄 Promoting bots...")
    promoted = 0
    for bot in other_bots:
        try:
            await promoter.promote_chat_member(chat_id, bot.id, **perms)
            promoted += 1
            await asyncio.sleep(0.5)
        except:
            pass
    await status.edit_text(f"✅ Promoted {promoted}/{len(other_bots)} bots")

@only_sudo
async def bye(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    try:
        await update.message.delete()
    except:
        pass
    for bot in bots:
        try:
            await bot.leave_chat(chat_id)
        except:
            pass
# ========================
# GAME'S'
# ========================
@only_sudo
async def game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    HELP_MENU = """━━━━━━━━━━━━━━━━━━━

〔 🎮 𝐆ᴀᴍᴇ 𝐙ᴏɴᴇ  〕

⟡ ᴅɪᴄᴇ
⟡ Qᴜɪᴢ
⟡ ᴀɴꜱᴡᴇʀ
⟡ ᴛᴛᴛ
⟡ ᴍᴏᴠᴇ

〔 🔫 𝐆ᴜɴ 𝐆ᴀᴍᴇ  〕

⟡ sʜᴏᴏᴛ
⟡ ʀᴇʟᴏᴀᴅ

━━━━━━━━━━━━━━━━━━━"""
        
    await update.message.reply_video(video=GAME_VIDEO_URL, caption=HELP_MENU, parse_mode="HTML")

def reset_roulette(chat_id):   
    cylinder = [0, 0, 0, 0, 0, 0]
    bullet_slot = random.randint(0, 5) 
    cylinder[bullet_slot] = 1
    ROULETTE_GAMES[chat_id] = {
        "cylinder": cylinder,
        "current_slot": 0,
        "active": True
    }

async def load(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    chat_id = update.effective_chat.id
    reset_roulette(chat_id)
    
    msg = (
        "🔫 Russian Roulette: Gun is Loaded!🔫\n\n"
        "Revolver me 6 slots hain aur 1 asli goli daal di gayi hai.\n"
        "Trigger dabane ke liye command bhejo:\n"
        "👉 `!shoot` ya `/shoot`"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def shoot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    chat_id = update.effective_chat.id
    user = update.effective_user
    
    
    user_mention = f'<a href="tg://user?id={user.id}">{user.first_name}</a>'
    
    
    if chat_id not in ROULETTE_GAMES or not ROULETTE_GAMES[chat_id]["active"]:
        reset_roulette(chat_id)
        
    game = ROULETTE_GAMES[chat_id]
    current_slot = game["current_slot"]
    is_bullet = game["cylinder"][current_slot]
    game["current_slot"] += 1
       
    status_msg = await update.message.reply_text(f"🤠 @{user.username or user.first_name} ne revolver uthayi...")
    await asyncio.sleep(1)
    await status_msg.edit_text("🔄 Cylinder ghumaya... aur...")
    await asyncio.sleep(1)
    
    if is_bullet:
       
        await status_msg.delete()
        game["active"] = False   
        
        dead_message = f"💥 BOOM!!! \n\n🪐 Kismat hi kharab hai teri {user_mention} !! Dher ho gaya tu !! 💀"
        
        try:
            
            await update.message.reply_video(
                video=GUN_VIDEO_URL,
                caption=dead_message,
                parse_mode="HTML"
            )
        except Exception as e:
            print(f"Error sending video: {e}")
            await update.message.reply_text(f"💥 BOOM!!!\n\n🪐 {user_mention} dher ho gaya! (Video send nahi ho payi)", parse_mode="HTML")
    else:
        
        remains = 6 - game["current_slot"]
        await status_msg.edit_text(f"ℹ️ CLICK...\n\n💨 Safe! @{user.username or user.first_name} bach gaya! \n🎰 Safe slots left: `{remains}`.")
        
      
        if game["current_slot"] >= 6:
            await update.message.reply_text("🔄 Saare safe slots khatam! Gun automatically reload ho gayi hai.")
            reset_roulette(chat_id)        
# ========================
# STATUS, HELP, OVER, DELAY CMD
# ========================
@only_sudo
async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uptime = int(time.time() - start_time)
    is_active = False
    chat_id = update.message.chat_id
    if chat_id in spam_tasks or chat_id in slide_tasks or chat_id in nc_tasks:
        is_active = True
    
    status_details = f"""
╔═════════════════╗

     𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ ᴬⁱʳ 𝐁ᴏᴛ !! 𝐒ᴛᴀᴛᴜ𝐒

‎╚═════════════════╝

𝐁ᴏᴛ𝐒 : {len(bots)}

𝐀ᴄᴛɪᴠ𝐄 𝐌ᴏᴅᴇ𝐒 : {len(nc_tasks) + len(style_tasks) + len(emo_tasks) + len(spam_tasks) + len(slide_tasks)}

━━━━━━━━━━━━━━━━━━━

𝐔ᴘᴛɪᴍ𝐄 : {uptime}s

𝐆ʟᴏʙᴀ𝐋 𝐑ᴇᴀᴄ𝐓 : 𝐎𝐅𝐅
𝐏ᴜʀɢ𝐄 𝐀ᴄᴛɪᴠ𝐄 : {"𝐎𝐍" if is_active else "𝐎𝐅𝐅"}

━━━━━━━━━━━━━━━━━━━

𝐎ᴛʜᴇ𝐑 𝐌ᴏᴅᴇ𝐒
𝐁ᴜʀsᴛ 𝐋ɪᴍɪᴛ: 10 𝐦sɢs
𝐁ᴜʀsᴛ 𝐃ᴇʟᴀʏ: {GLOBAL_DELAY}s
𝐒ᴡɪᴛᴄʜ 𝐃ᴇʟᴀʏ: {GLOBAL_DELAY}s
𝐒ᴘᴀᴍ 𝐃ᴇʟᴀʏ: {GLOBAL_DELAY}s

‎╔═════════════════╗

‎             𝐅ᴇᴀʀ𝐎ғ𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ
‎
‎‎╚═════════════════╝
"""
    
    await update.message.reply_video(
        video=STATUS_VIDEO_URL, 
        caption=f"‎ᴘᴏᴡᴇʀᴇᴅ ʙʏ : ʏᴏᴜʀsss ᴘʏ\n\n{status_details}", 
        parse_mode="HTML"
    )
    
X = base64.b64decode(
    "8J2QjuG0ocm04bSHyoAg4p6gIPCdkJjhtI/htJzwnZCR6pyx8J2QkuqcsSAhISDwn6q9"
).decode()

async def owr(update, context):

    await update.message.reply_text(X)

@only_sudo
async def Easy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    EASY_MENU = """━━━━━━━━━━━━━━━━━━━

  〔 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ 〕ᴬⁱʳ 𝐁ᴏᴛ !!

━━━━━━━━━━━━━━━━━━━

  — 𝐑ᴇɴᴀᴍᴇ 𝐄ɴɢɪɴᴇ —

‡ ɴᴄ
‡ sᴛʏʟᴇ
‡ ᴇᴍᴏ

━━━━━━━━━━━━━━━━━━━

  — 𝐅ʟᴏᴏᴅ 𝐄ɴɢɪɴᴇ —

★ ꜱᴘᴀᴍ

━━━━━━━━━━━━━━━━━━━

  — 𝐒ʟɪᴅᴇ 𝐄ɴɢɪɴᴇ —

★ ꜱʟɪᴅᴇ

━━━━━━━━━━━━━━━━━━━

  — 𝐆ᴀᴍᴇ 𝐙ᴏɴᴇ —

★ ɢᴀᴍᴇs

━━━━━━━━━━━━━━━━━━━

  — 𝐒ʏꜱᴛᴇᴍ 𝐂ᴏɴᴛʀᴏʟ —

★ ᴘɪɴɢ
★ ᴛɪᴍᴇ
★ ᴅᴇʟᴀʏ
★ ꜱᴛᴀᴛᴜꜱ
★ ꜱᴛᴏᴘ

━━━━━━━━━━━━━━━━━━━

   — 𝐎ᴡɴᴇʀ 𝐏ᴀɴᴇʟ —

★ ꜱᴜᴅᴏ
★ unꜱᴜᴅᴏ
★ ᴛᴇᴀᴍ
★ ᴀᴅᴍɪɴ
★ ʙʏᴇ

━━━━━━━━━━━━━━━━━━━
           𝐆αmє 𝐎vєr ~ /Oᴠᴇʀ
━━━━━━━━━━━━━━━━━━━

       〔 𝐅ᴇᴀʀ𝐎ғ𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ 〕

━━━━━━━━━━━━━━━━━━━"""
        
    await update.message.reply_video(video=EASY_VIDEO_URL, caption=EASY_MENU, parse_mode="HTML")

@only_sudo
async def over(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ist = timezone(timedelta(hours=5, minutes=30))
    now = datetime.now(ist)

    current_time = now.strftime("%I:%M:%S %p")
    current_day = now.strftime("%A")
    current_date = now.strftime("%B %d, %Y")

    over_message = f"""
━━━━━━━━━━━━━━━━━━━

       〔 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ 〕

━━━━━━━━━━━━━━━━━━━    
    
𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! ᴋɪ ɢᴜʟᴀᴍɪ ᴋʀ ᴋᴇᴇᴅᴇ !! 🤍

𝐓ɪᴍᴇ : {current_time}
𝐃ᴀʏ : {current_day}
𝐃ᴀᴛᴇ : {current_date}

━━━━━━━━━━━━━━━━━━━

       〔 𝐅ᴇᴀʀ𝐎ғ𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ 〕

━━━━━━━━━━━━━━━━━━━
"""
    
    await update.message.reply_video(
        video=OVER_VIDEO_URL,
        caption=over_message,
        parse_mode="HTML"
    )

@only_sudo
async def delay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global GLOBAL_DELAY

    if not context.args:
        await update.message.reply_text(
            f"⏱ Current delay: {GLOBAL_DELAY}s\nUsage: !delay 0.05"
        )
        return

    try:
        new_delay = float(context.args[0])

        if new_delay < 0.05 or new_delay > 1.0:
            await update.message.reply_text(
                "❌ Delay must be between 0.05 and 1.0 seconds."
            )
            return

        GLOBAL_DELAY = new_delay

        await update.message.reply_text(
            f"✅ Delay set to {GLOBAL_DELAY}s"
        )

    except:
        await update.message.reply_text("❌ Invalid number")


@only_sudo
async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("⚡ Pong!")


@only_sudo
async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    value = random.randint(1, 6)
    await update.message.reply_text(f"🎲 Dice → {value}")


@only_sudo
async def time(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.now().strftime("%I:%M:%S %p")
    await update.message.reply_text(f"🕒 Time → {now}")


QUIZ_QUESTIONS = [
    {
        "question": "👑 Who is strongest in com?",
        "answer": "yoursss"
    },
    {
        "question": "🌍 Capital of Japan?",
        "answer": "tokyo"
    },
    {
        "question": "⚡ 5 + 7 = ?",
        "answer": "12"
    },
    {
        "question": "🎮 Creator of Minecraft?",
        "answer": "notch"
    },
    {
        "question": "🕷️ Which planet is called Red Planet?",
        "answer": "mars"
    }
]

current_quiz = {}
ttt_games = {}


@only_sudo
async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):

    q = random.choice(QUIZ_QUESTIONS)

    current_quiz[update.effective_chat.id] = q["answer"]

    await update.message.reply_text(
        f"❓ 𝐐ᴜɪᴢ 𝐓ɪᴍᴇ ❓\n\n{q['question']}"
    )


@only_sudo
async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE):

    chat_id = update.effective_chat.id

    if chat_id not in current_quiz:
        return await update.message.reply_text(
            "❌ No active quiz!"
        )

    user_answer = " ".join(context.args).lower()

    if user_answer == current_quiz[chat_id]:
        await update.message.reply_text("✅ 7 crore ⚡")
    else:
        await update.message.reply_text("❌ dimag lga lwde 💀")

    del current_quiz[chat_id]


WIN_PATTERNS = [
    [0,1,2],
    [3,4,5],
    [6,7,8],
    [0,3,6],
    [1,4,7],
    [2,5,8],
    [0,4,8],
    [2,4,6]
]


def render_board(board):
    return f'''
{board[0]} | {board[1]} | {board[2]}
---------
{board[3]} | {board[4]} | {board[5]}
---------
{board[6]} | {board[7]} | {board[8]}
'''


def check_win(board, symbol):

    for pattern in WIN_PATTERNS:
        if all(board[i] == symbol for i in pattern):
            return True

    return False


@only_sudo
async def ttt(update: Update, context: ContextTypes.DEFAULT_TYPE):

    board = ["1","2","3","4","5","6","7","8","9"]

    ttt_games[update.effective_chat.id] = {
        "board": board,
        "turn": "X"
    }

    await update.message.reply_text(
        "🎮 TicTacToe Started!\n\n"
        + render_board(board)
        + "\n\nUse: !move <position>"
    )


@only_sudo
async def move(update: Update, context: ContextTypes.DEFAULT_TYPE):

    chat_id = update.effective_chat.id

    if chat_id not in ttt_games:
        return await update.message.reply_text(
            "❌ No active game!"
        )

    if not context.args:
        return await update.message.reply_text(
            "Usage: !move 1-9"
        )

    game = ttt_games[chat_id]

    board = game["board"]
    turn = game["turn"]

    try:
        pos = int(context.args[0]) - 1

    except:
        return await update.message.reply_text(
            "❌ Invalid number!"
        )

    if pos < 0 or pos > 8:
        return await update.message.reply_text(
            "❌ Choose 1-9"
        )

    if board[pos] in ["X", "O"]:
        return await update.message.reply_text(
            "❌ Already used!"
        )

    board[pos] = turn

    if check_win(board, turn):

        await update.message.reply_text(
            render_board(board)
            + f"\n\n🏆 {turn} Wins!"
        )

        del ttt_games[chat_id]
        return

    if all(x in ["X", "O"] for x in board):

        await update.message.reply_text(
            render_board(board)
            + "\n\n🤝 Draw!"
        )

        del ttt_games[chat_id]
        return

    game["turn"] = "O" if turn == "X" else "X"

    await update.message.reply_text(
        render_board(board)
        + f"\n\n🎯 Turn: {game['turn']}"
    )
# ===============
# BOT STARTUP
# ===============
async def run_all_bots():
    global start_time
    start_time = tm.time()

    if not TOKENS:
        print("❌ No bot tokens provided!")
        return

    MAIN_BOT_TOKEN = TOKENS[0]

    for token in TOKENS:
        try:
            app = Application.builder().token(token).build()
            
            # NC Commands
            app.add_handler(PrefixHandler("/", "nc", nc))
            app.add_handler(PrefixHandler("/", "style", style))
            app.add_handler(PrefixHandler("/", "emo", emo))
            
            # Spam Commands
            app.add_handler(PrefixHandler("/", "spam", spam))            
            
            # Slide Commands
            app.add_handler(PrefixHandler("/", "slide", slide))            
                                  
            # Stop Commands           
            app.add_handler(PrefixHandler("/", "stop", stop))
            
            # Owner/Sudo Commands
            app.add_handler(PrefixHandler("/", "sudo", sudo))
            app.add_handler(PrefixHandler("/", "unsudo", unsudo))
            app.add_handler(PrefixHandler("/", "team", team))
            app.add_handler(PrefixHandler("/", "admin", admin))
            app.add_handler(PrefixHandler("/", "bye", bye))
            app.add_handler(PrefixHandler("/", "owr", owr))
            
                       # Main Bot Commands Only
            if token == MAIN_BOT_TOKEN:
                app.add_handler(PrefixHandler("/", "games", game))
                app.add_handler(PrefixHandler("/", "reload", load))                
                app.add_handler(PrefixHandler("/", "shoot", shoot))                
                app.add_handler(PrefixHandler("/", "status", status))
                app.add_handler(PrefixHandler("/", "easy", Easy))
                app.add_handler(PrefixHandler("/", "over", over))
                app.add_handler(PrefixHandler("/", "delay", delay))

                app.add_handler(PrefixHandler("/", "ping", ping))
                app.add_handler(PrefixHandler("/", "dice", dice))
                app.add_handler(PrefixHandler("/", "time", time))

                app.add_handler(PrefixHandler("/", "quiz", quiz))
                app.add_handler(PrefixHandler("/", "answer", answer))

                app.add_handler(PrefixHandler("/", "ttt", ttt))
                app.add_handler(PrefixHandler("/", "move", move))
            
            apps.append(app)
            bots.append(app.bot)
            await app.initialize()
            await app.start()
            await app.updater.start_polling()
            print(f"𝐁ᴏᴛ !! {token[:10]}...")
        except Exception as e:
            print(f"❌ Failed to start bot: {e}")
    
    print(f"\n𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ ᴬⁱʳ 𝐁ᴏᴛ !!")
    print(f"🤖 Total bots online: {len(bots)}")
    print(f"👑 Owner ID: {OWNER_ID}")
    print(f"⚙️ Prefix: !")
    await asyncio.Event().wait()

# ======================
# MAIN EXECUTION
# ======================
if __name__ == "__main__":
    try:
        
        asyncio.run(run_all_bots())
    except (KeyboardInterrupt, SystemExit):
        print("\n🛑 Bots stopped manually.")