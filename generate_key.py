import uuid
import json
import telegram
import os
from datetime import datetime
import asyncio

TELEGRAM_TOKEN = os.getenv("8493322930:AAFBS9hEkEXUJSLG0CluY3SACRrXHD4OFoY")
CHAT_ID = os.getenv("8478036192")
RENDER_DOMAIN = "https://vless-server-q0tx.onrender.com"  # Замени после деплоя
PUBLIC_KEY = os.getenv("/ajsdaQ/tcdHYYwLas1tob88bYKBt6aRXSZypIA4/34=")

async def send_to_telegram(message):
    bot = telegram.Bot(token=TELEGRAM_TOKEN)
    await bot.send_message(chat_id=CHAT_ID, text=message)

def generate_vless_key():
    new_uuid = str(uuid.uuid4())
    vless_url = f"vless://{new_uuid}@{RENDER_DOMAIN}:8443?type=tcp&security=reality&pbk={PUBLIC_KEY}&fp=chrome&sni=vk.ru&sid=&flow=xtls-rprx-vision#VLESS-Bypass-VK-Mail"
    with open("/usr/local/etc/xray/config.json", "r") as f:
        config = json.load(f)
    config["inbounds"][0]["settings"]["clients"][0]["id"] = new_uuid
    with open("/usr/local/etc/xray/config.json", "w") as f:
        json.dump(config, f, indent=2)
    return vless_url

async def main():
    key = generate_vless_key()
    message = f"Новый VLESS-ключ ({datetime.now()}):\n{key}"
    await send_to_telegram(message)

if __name__ == "__main__":
    asyncio.run(main())
