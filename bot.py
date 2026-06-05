import os
import json
import random
from aiohttp import web, ClientSession

# 1. Fetch Environment Variables from PythonAnywhere
TOKEN = os.getenv("TELEGRAM_TOKEN")
API_URL = f"https://api.telegram.org/bot{TOKEN}/"

# A collection of simple, uplifting text responses
BOOSTS = [
    "🔥 Reminder: You are completely capable of handling whatever comes your way today. Keep pushing!",
    "✨ Your vibe is unmatched. The world is genuinely better with you in it.",
    "🚀 Block out the noise, lock in, and go after what you want. You've got this!",
    "🔋 Take a deep breath. You are doing a lot better than you give yourself credit for.",
    "🌟 You have a great energy surrounding you. Keep shining and staying true to yourself.",
    "💯 Small progress is still progress. Be proud of how far you've come!"
]

# 2. Main Webhook Route
async def handle_webhook(request):
    try:
        body = await request.text()
        update = json.loads(body)
        
        message = update.get("message", {})
        chat_id = message.get("chat", {}).get("id")
        text = message.get("text", "").strip()
        
        if chat_id and text:
            if text.startswith("/start"):
                reply_text = (
                    "🌟 **Welcome to AuraBoost!**\n\n"
                    "Whenever you need a reminder of your potential or a quick energy boost, just send me any text message!"
                )
            else:
                # Pick a random positive text boost
                reply_text = random.choice(BOOSTS)
                
            # Send the text back to Telegram
            async with ClientSession() as session:
                send_url = f"{API_URL}sendMessage"
                payload = {"chat_id": chat_id, "text": reply_text, "parse_mode": "Markdown"}
                await session.post(send_url, data=payload)
                
    except Exception as e:
        print(f"Webhook processing error: {e}")
        
    return web.Response(text="OK")

async def handle_health(request):
    return web.Response(text="AuraBoost Gateway is Active!")

# 3. Application setup
app = web.Application()
app.router.add_post('/webhook', handle_webhook)
app.router.add_get('/', handle_health)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    web.run_app(app, host='0.0.0.0', port=port)
