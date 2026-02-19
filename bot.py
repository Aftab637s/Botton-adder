import asyncio
import urllib.request
import json
from pyrogram import Client, filters

# Event loop fix for Heroku
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

# Yahan apni details fill karein
API_ID = 31492116  
API_HASH = "be3f66039951f8eebc4c609c66fb17a5" 
BOT_TOKEN = "8030942691:AAHFe6sZX4-fqjeyuwKvkv7iNvxpd_QIX7Q" 

# Bot ka setup
app = Client("AutoButtonBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

BUTTON_TEXT = "BACK-UP CHANNEL 💙"
BUTTON_URL = "https://t.me/AKDRAMAHUB"

@app.on_message(filters.channel)
async def auto_add_button(client, message):
    try:
        # Hum direct Telegram server ko raw API request bhejenge (Pyrogram bypass)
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
                            "style": "primary"  # <--- YAHI WO MAGIC HAI JISSE BLUE COLOR AAYEGA!
                        }
                    ]
                ]
            }
        }
        
        # Request bhejne ka code
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
        
        # Non-blocking request
        await asyncio.to_thread(urllib.request.urlopen, req)
        
        print("Blue Button successfully added to a new post!")
        
    except Exception as e:
        print(f"Error aagaya: {e}")

if __name__ == "__main__":
    print("Bot start ho gaya hai! Intezaar kar raha hoon nayi posts ka...")
    app.run()
