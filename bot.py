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
BOT_USERNAME = "Forwordbotnewbot" 
IMAGE_URL = "https://i.ibb.co/TBwGd4Dw/upload.jpg"

# Bot ka setup
app = Client("AutoButtonBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# Memory mein sabke channels ka data save karne ke liye dictionary
channel_buttons = {}

def start_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Add Me To Your Channel ➕", url=f"https://t.me/{BOT_USERNAME}?startchannel=true")],
        [InlineKeyboardButton("🛠 Support", url="https://t.me/+mwskyLb4LFc1ODJl"), 
         InlineKeyboardButton("❓ Help", callback_data="help_menu")] 
    ])

# ==========================================
# 1. START COMMAND
# ==========================================
@app.on_message(filters.command("start") & filters.private)
async def start_command(client, message):
    text = f"**Hello {message.from_user.first_name}! 👑\n\nMain ek Advanced Auto-Button Bot hoon. Ab har channel apna alag button laga sakta hai! ✨**"
    await message.reply_photo(photo=IMAGE_URL, caption=text, reply_markup=start_keyboard())

# ==========================================
# 2. HELP MENU (Nayi command ki jankari ke sath)
# ==========================================
@app.on_callback_query(filters.regex("help_menu"))
async def help_callback(client, callback_query):
    help_text = "**💡 Help Menu\n\nApne channel mein apna button set karne ke liye, channel mein yeh bhejein:\n\n`/setbutton Aapka Text - https://aapkalink.com`\n\n(Dhyan rahe, Text aur Link ke beech mein ' - ' lagana zaroori hai). Main is command ko khud delete kar dunga aur aapka button save kar lunga!**"
    
    keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="start_menu")]])
    await callback_query.message.edit_caption(caption=help_text, reply_markup=keyboard)

@app.on_callback_query(filters.regex("start_menu"))
async def start_callback(client, callback_query):
    text = f"**Hello {callback_query.from_user.first_name}! 👑\n\nMain ek Advanced Auto-Button Bot hoon. Ab har channel apna alag button laga sakta hai! ✨**"
    await callback_query.message.edit_caption(caption=text, reply_markup=start_keyboard())

# ==========================================
# 3. SET BUTTON COMMAND (Channel ke andar set karne ke liye)
# ==========================================
@app.on_message(filters.channel & filters.regex(r"^/setbutton (.+) - (.+)"))
async def save_button(client, message):
    try:
        # User ne jo text aur link bheja, use alag nikalna
        text = message.matches[0].group(1).strip()
        url = message.matches[0].group(2).strip()
        
        # Channel ki ID ke hisaab se uska button save karna
        channel_buttons[message.chat.id] = {"text": text, "url": url}
        
        # Command wali post ko delete karna taaki channel clear rahe
        await message.delete()
        
        # Confirm karne ke liye 3 second ka message dikhana
        conf = await client.send_message(message.chat.id, f"✅ **Success!** Is channel ke liye button set ho gaya: **{text}**")
        await asyncio.sleep(3)
        await conf.delete()
    except Exception as e:
        print(e)

# ==========================================
# 4. AUTO BUTTON (Jo channel ne set kiya hai wahi lagana)
# ==========================================
@app.on_message(filters.channel & ~filters.regex(r"^/setbutton"))
async def auto_add_button(client, message):
    chat_id = message.chat.id
    
    # Agar channel walo ne koi button set nahi kiya, toh kuch mat karo
    if chat_id not in channel_buttons:
        return
        
    btn_text = channel_buttons[chat_id]["text"]
    btn_url = channel_buttons[chat_id]["url"]
    
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageReplyMarkup"
        payload = {
            "chat_id": chat_id,
            "message_id": message.id,
            "reply_markup": {
                "inline_keyboard": [
                    [
                        {
                            "text": btn_text,
                            "url": btn_url,
                            "style": "primary"
                        }
                    ]
                ]
            }
        }
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
        await asyncio.to_thread(urllib.request.urlopen, req)
        print("Blue Button lag gaya!")
    except Exception as e:
        print(f"Error aagaya: {e}")

if __name__ == "__main__":
    print("Bot start ho gaya hai! Intezaar kar raha hoon nayi posts ka...")
    app.run()
