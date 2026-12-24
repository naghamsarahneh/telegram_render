import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# التوكن (على Render نمرره عبر Environment Variable، ومحلياً نستخدم قيمة مؤقتة)
BOT_TOKEN = os.environ.get("BOT_TOKEN", "PASTE_YOUR_OWN_TOKEN_HERE")
TELEGRAM_API_URL = "https://api.telegram.org/bot{token}/sendMessage"


def extract_message(update):
    message = update["message"]
    chat_id = message["chat"]["id"]
    text = message.get("text", "")
    return chat_id, text


def send_telegram_reply(token, chat_id, text):
    url = TELEGRAM_API_URL.format(token=token)
    payload = {"chat_id": chat_id, "text": text}
    return requests.post(url, json=payload)


def respond(message):
    msg = message.lower()

    # 1) حالة الطلب (Order Status)
    if any(w in msg for w in ["order", "status", "track", "delivery", "shipment"]):
        return "Your order #1024 has been shipped and is expected to arrive within 3 days."

    # 2) الشكاوى (Complaints)
    if any(w in msg for w in ["complaint", "problem", "damaged", "late", "refund", "complain"]):
        return "We are sorry for the inconvenience. Your complaint has been registered and our team will contact you shortly."

    # 3) ساعات العمل (Business Hours)
    if any(w in msg for w in ["hours", "open", "close", "business", "working"]):
        return "Our business hours are Sunday to Thursday, 9 AM to 5 PM."

    return "I'm not sure I understand. Can you rephrase?"


@app.route("/webhook", methods=["POST"])
def telegram_webhook():
    update = request.get_json()
    chat_id, text = extract_message(update)
    reply = respond(text)
    send_telegram_reply(BOT_TOKEN, chat_id, reply)
    return jsonify({"ok": True})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)