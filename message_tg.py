import requests

BOT_TOKEN = "BOT_TOKEN"
CHAT_ID = "CHAT_ID"
TEXT_FILE = "message.txt"


def send_message():
    with open(TEXT_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}

    response = requests.post(url, data=payload)

    if response.status_code == 200:
        print("Message sent OK")
    else:
        print("Error sending:", response.text)


if __name__ == "__main__":
    send_message()
