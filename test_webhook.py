from unittest.mock import patch
from webhook import app

client = app.test_client()


def make_update(text, chat_id=987654321):
    return {
        "update_id": 123456,
        "message": {
            "message_id": 1,
            "chat": {"id": chat_id, "type": "private"},
            "text": text,
            "from": {"id": 111, "first_name": "Sam"},
        },
    }


test_messages = [
    "What is the status of my order?",
    "I have a complaint about a damaged item",
    "What are your business hours?",
    "How do I cook pasta?",
]

# نستبدل requests.post عشان ما يصير اتصال حقيقي بتيليجرام أثناء الاختبار
with patch("requests.post") as mock_post:
    for msg in test_messages:
        response = client.post("/webhook", json=make_update(msg))
        args, kwargs = mock_post.call_args
        payload = kwargs["json"]

        print("User:", msg)
        print("Bot :", payload["text"])
        print("HTTP:", response.status_code, response.get_json())
        print("-" * 50)