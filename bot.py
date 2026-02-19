import asyncio
# Event loop fix for Heroku
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

import urllib.request
import json
from pyrogram import Client, filters, enums
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from pyrogram.errors import UserNotParticipant
from motor.motor_asyncio import AsyncIOMotorClient

# ==========================================
# 👑 CONFIGURATION (Sab kuch set hai)
# ==========================================
API_ID = 31492116  
API_HASH = "be3f66039951f8eebc4c609c66fb17a5" 
BOT_TOKEN = "8030942691:AAHFe6sZX4-fqjeyuwKvkv7iNvxpd_QIX7Q" 
BOT_USERNAME = "Forwordbotnewbot" 
IMAGE_URL = "https://i.ibb.co/TBwGd4Dw/upload.jpg"

ADMIN_ID = 7954762405
FSUB_CHANNEL = "AKDRAMAHUB" 
MONGO_URL = "mongodb+srv://yaemiko:yaemiko69@cluster0.ojfsgey.mongodb.net/?retryWrites=true&w=majority"

app = Client("AutoButtonBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# ==========================================
# 🧠 MONGODB DATABASE SETUP
# ==========================================
mongo_client = AsyncIOMotorClient(MONGO_URL)
db = mongo_client["AutoButtonBot"]
users_col = db["users"]       # Logon ka data (Broadcast ke liye)
channels_col = db["channels"] # Channels ke button ka data

# ==========================================
# 🧲 FORCE SUBSCRIBE LOGIC & KEYBOARDS
# ==========================================
def start_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Add Me To Your Channel ➕", url=f"https://t.me/{BOT_USERNAME}?startchannel=true")],
        [InlineKeyboardButton("🛠 Support", url="https://t.me/+mwskyLb4LFc1ODJl"), 
         InlineKeyboardButton("❓ Help", callback_data="help_menu")] 
    ])

def fsub_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📢 Join Channel First", url=f"https://t.me/{FSUB_CHANNEL}")],
        [InlineKeyboardButton("🔄 I Have Joined", callback_data="check_fsub")]
    ])

async def check_fsub(client, user_id):
    if user_id == ADMIN_ID: # Boss ko check mat karo
        return True
    try:
        member = await client.get_chat_member(FSUB_CHANNEL, user_id)
        if member.status in [enums.ChatMemberStatus.LEFT, enums.ChatMemberStatus.BANNED]:
            return False
        return True
    except UserNotParticipant:
        return False
    except Exception:
        return True

# ==========================================
# 1. START COMMAND
# ==========================================
@app.on_message(filters.command("start") & filters.private)
async def start_command(client, message):
    user_id = message.from_user.id
    
    # User ko Memory mein save karna (Broadcast ke liye)
    if not await users_col.find_one({"user_id": user_id}):
        await users_col.insert_one({"user_id": user_id})

    # Force Sub Check
    if not await check_fsub(client, user_id):
        await message.reply_photo(
            photo=IMAGE_URL,
            caption="**🛑 Rukiye!\n\nBot ko use karne ke liye pehle hamara official channel join karna zaroori hai. Niche diye gaye button se join karein aur phir 'I Have Joined' par click karein.**",
            reply_markup=fsub_keyboard()
        )
        return

    text = f"**Hello {message.from_user.first_name}! 👑\n\nMain ek Advanced Auto-Button Bot hoon. Ab har channel apna alag button laga sakta hai! ✨**"
    await message.reply_photo(photo=IMAGE_URL, caption=text, reply_markup=start_keyboard())

# ==========================================
# F-SUB CALLBACK (Jab log 'I Have Joined' dabayen)
# ==========================================
@app.on_callback_query(filters.regex("check_fsub"))
async def fsub_callback(client, callback_query):
    user_id = callback_query.from_user.id
    if not await check_fsub(client, user_id):
        await callback_query.answer("Aapne abhi tak channel join nahi kiya hai! ❌", show_alert=True)
        return
    
    await callback_query.answer("Verification Successful! ✅", show_alert=False)
    text = f"**Hello {callback_query.from_user.first_name}! 👑\n\nMain ek Advanced Auto-Button Bot hoon. Ab har channel apna alag button laga sakta hai! ✨**"
    await callback_query.message.edit_caption(caption=text, reply_markup=start_keyboard())

# ==========================================
# HELP MENU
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
# 👑 BROADCAST COMMAND (Sirf King of Devil ke liye)
# ==========================================
@app.on_message(filters.command("broadcast") & filters.private & filters.user(ADMIN_ID))
async def broadcast_cmd(client, message):
    if not message.reply_to_message:
        await message.reply_text("❌ Kripya us message ka reply karein jise aap sabko bhejna chahte hain (jaise photo, video ya text).\n\nCommand: `/broadcast`")
        return
    
    users = await users_col.find().to_list(length=None)
    sent, failed = 0, 0
    m = await message.reply_text(f"⏳ Broadcast shuru ho raha hai... (Total users: {len(users)})")
    
    for user in users:
        try:
            await message.reply_to_message.copy(user["user_id"])
            sent += 1
            await asyncio.sleep(0.1) 
        except Exception:
            failed += 1
    
    await m.edit_text(f"✅ **Broadcast Khatam!**\n\n📤 Bheja gaya: {sent}\n❌ Fail hua: {failed}")

# ==========================================
# 3. SET BUTTON COMMAND (Channel ke andar set karne ke liye)
# ==========================================
@app.on_message(filters.channel & filters.regex(r"^/setbutton (.+) - (.+)"))
async def save_button(client, message):
    try:
        text = message.matches[0].group(1).strip()
        url = message.matches[0].group(2).strip()
        
        # MongoDB mein channel ka data save karna (Permanent)
        await channels_col.update_one(
            {"chat_id": message.chat.id}, 
            {"$set": {"text": text, "url": url}}, 
            upsert=True
        )
        await message.delete()
        conf = await client.send_message(message.chat.id, f"✅ **Success!** Is channel ke liye button MongoDB me save ho gaya: **{text}**")
        await asyncio.sleep(3)
        await conf.delete()
    except Exception as e:
        print(e)

# ==========================================
# 4. AUTO BUTTON (Jo channel ne MongoDB me set kiya hai)
# ==========================================
@app.on_message(filters.channel & ~filters.regex(r"^/setbutton"))
async def auto_add_button(client, message):
    chat_id = message.chat.id
    
    # Database se check karna
    channel_data = await channels_col.find_one({"chat_id": chat_id})
    if not channel_data:
        return
        
    btn_text = channel_data["text"]
    btn_url = channel_data["url"]
    
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageReplyMarkup"
        payload = {
            "chat_id": chat_id,
            "message_id": message.id,
            "reply_markup": {
                "inline_keyboard": [
                    [{"text": btn_text, "url": btn_url, "style": "primary"}]
                ]
            }
        }
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
        await asyncio.to_thread(urllib.request.urlopen, req)
    except Exception as e:
        print(f"Error aagaya: {e}")

if __name__ == "__main__":
    print("VIP Bot start ho gaya hai! Intezaar kar raha hoon nayi posts ka...")
    app.run()
