import requests

from app.config import Config


class TelegramNotifier:

    @staticmethod
    def send(message: str):

        url = f"https://api.telegram.org/bot{Config.BOT_TOKEN}/sendMessage"

        payload = {
            "chat_id": Config.CHAT_ID,
            "text": message,
            "parse_mode": "Markdown"
        }

        response = requests.post(url, json=payload, timeout=20)

        return response.json()