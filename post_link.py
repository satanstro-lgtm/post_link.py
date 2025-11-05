import os
import requests

YT_LINK = os.getenv("YT_LINK")  # ضع الرابط كـ secret في GitHub
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK")  # اختياري
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")    # اختياري
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")# اختياري

message = f"شوفوا الفيديو القصير دا: {YT_LINK}"

def post_discord():
    if not DISCORD_WEBHOOK:
        return
    data = {"content": message}
    r = requests.post(DISCORD_WEBHOOK, json=data, timeout=15)
    print("Discord:", r.status_code, r.text)

def post_telegram():
    if not (TELEGRAM_TOKEN and TELEGRAM_CHAT_ID):
        return
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
    r = requests.post(url, data=payload, timeout=15)
    print("Telegram:", r.status_code, r.text)

if __name__ == "__main__":
    if not YT_LINK:
        raise SystemExit("Set YT_LINK environment variable")
    post_discord()
    post_telegram()
    print("Done")
