import os
import json
import time
import random
import urllib.request
import urllib.parse

# 1. Fetch Environment Variable from Replit Secrets
TOKEN = os.getenv("TELEGRAM_TOKEN")
API_URL = f"https://api.telegram.org/bot{TOKEN}/"

BOOSTS = [
    "🔥 Reminder: You are completely capable of handling whatever comes your way today. Keep pushing!",
    "✨ Your vibe is unmatched. The world is genuinely better with you in it.",
    "🚀 Block out the noise, lock in, and go after what you want. You've got this!",
    "🔋 Take a deep breath. You are doing a lot better than you give yourself credit for.",
    "🌟 You have a great energy surrounding you. Keep shining and staying true to yourself.",
    "💯 Small progress is still progress. Be proud of how far you've come!"
]

def send_message(chat_id, text):
    url = API_URL + "sendMessage"
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": text, "parse_mode": "Markdown"}).encode("utf-8")
    try:
        req = urllib.request.Request(url, data=data)
        urllib.request.urlopen(req)
    except Exception as e:
        print(f"Error sending message: {e}")

# 2. Replit Continuous Polling Loop
def bot_polling():
    offset = 0
    print("AuraBoost is officially running on Replit... Listening for messages!")
    
    while True:
        try:
            url = API_URL + f"getUpdates?offset={offset}&timeout=30"
            req = urllib.request.urlopen(url, timeout=35)
            response = json.loads(req.read().decode("utf-8"))
            
            if response.get("ok") and response.get("result"):
                for update in response["result"]:
                    offset = update["update_id"] + 1
                    message = update.get("message", {})
                    chat_id = message.get("chat", {}).get("id")
                    text = message.get("text", "").strip()
                    
                    if not chat_id or not text:
                        continue
                        
                    if text.startswith("/start"):
                        send_message(chat_id, "🌟 **Welcome to AuraBoost!**\n\nWhenever you need a positive reminder or a quick boost of energy, just send me any text message!")
                    else:
                        send_message(chat_id, random.choice(BOOSTS))
                        
        except Exception as e:
            # Safely handle timeouts or network stutters
            print(f"Polling loop timeout or error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    bot_polling()
