import asyncio
# Event loop fix for Heroku
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

import urllib.request
import json
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Yahan apni details fill karein
API_ID = 31492116  
API_HASH = "be3f66039951f8eebc4c609c66fb17a5" 
BOT_TOKEN = "8030942691:AAHFe6sZX4-fqjeyuwKvkv7iNvxpd_QIX7Q" 

# MAINE YAHAN AAPKA USERNAME THEEK KAR DIYA HAI
BOT_USERNAME = "Forwordbotnewbot" 

# Bot ka setup
app = Client("AutoButtonBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)


# ==========================================
# 1. START COMMAND (Bot ki private chat ke liye)
# ==========================================
@app.on_message(filters.command("start") & filters.private)
async def start_command(client, message):
    text = f"Hello {message.from_user.first_name}! 👑\n\nMain ek Auto-Button Bot hoon. Mujhe apne channel mein Admin banao, aur main har nayi post par automatically stylish blue button laga dunga! ✨"
    
    # Start message ke buttons
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Add Me To Your Channel ➕", url=f"https://t.me/{BOT_USERNAME}?startchannel=true")],
        [InlineKeyboardButton("💙 Back-up Channel", url="https://t.me/AKDRAMAHUB")],
        [InlineKeyboardButton("🛠 Support", url="https://t.me/AKDRAMAHUB"), 
         InlineKeyboardButton("❓ Help", url="https://t.me/AKDRAMAHUB")] 
    ])
    
    await message.reply_text(text, reply_markup=keyboard)


# ==========================================
# 2. HELP COMMAND
# ==========================================
@app.on_message(filters.command("help") & filters.private)
async def help_command(client, message):
    help_text = "💡 **Help Menu**\n\nBas mujhe apne channel mein add karein aur Admin banayein (Post & Edit messages ki permission ke sath). Uske baad channel mein kuch bhi bhejein, main khud button laga dunga!"
    await message.reply_text(help_text)


# ==========================================
# 3. AUTO BUTTON (Channel posts ke liye - BLUE)
# ==========================================
BUTTON_TEXT = "BACK-UP CHANNEL 💙"
BUTTON_URL = "https://t.me/AKDRAMAHUB"

@app.on_message(filters.channel)
async def auto_add_button(client, message):
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageReplyMarkup"
        payload = {
            "chat_id": message.chat.id,
            "message_id": message.id,
            "reply_markup": {
                "inline_keyboard": [
                    [
                        {
                            "text": BUTTON_TEXT,
                            "url": BUTTON_URL,
                            "style": "primary"
                        }
                    ]
                ]
            }
        }
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
        await asyncio.to_thread(urllib.request.urlopen, req)
        print("Blue Button successfully added to a new post!")
    except Exception as e:
        print(f"Error aagaya: {e}")

if __name__ == "__main__":
    print("Bot start ho gaya hai! Intezaar kar raha hoon nayi posts ka...")
    app.run()
