from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Yahan apni details fill karein
API_ID = 31492116  # Apna API ID yahan dalein (sirf numbers hongi)
API_HASH = "be3f66039951f8eebc4c609c66fb17a5" # Ise inverted commas (" ") ke andar hi rakhna
BOT_TOKEN = "8030942691:AAHFe6sZX4-fqjeyuwKvkv7iNvxpd_QIX7Q" # Ise bhi inverted commas ke andar rakhna

# Bot ka setup
app = Client("AutoButtonBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# Aapke Button ki details
BUTTON_TEXT = "BACK-UP CHANNEL 💙"
BUTTON_URL = "https://t.me/AKDRAMAHUB"

# Yeh function channel ki har nayi message par button lagayega
@app.on_message(filters.channel)
async def auto_add_button(client, message):
    try:
        keyboard = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton(text=BUTTON_TEXT, url=BUTTON_URL)]
            ]
        )
        
        await message.edit_reply_markup(reply_markup=keyboard)
        print("Button successfully added to a new post!")
        
    except Exception as e:
        print(f"Error aagaya: {e}")

if __name__ == "__main__":
    print("Bot start ho gaya hai! Intezaar kar raha hoon nayi posts ka...")
    app.run()
