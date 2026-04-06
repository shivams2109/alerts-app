import functions_framework
import requests
import json
import os

CHAT_WEBHOOK_URL = os.getenv("CHAT_WEBHOOK_URL")
CHAT_CARD = os.getenv("CARD")

@functions_framework.http
def send_card_to_chat(request):
    try:
        card_payload = json.loads(CHAT_CARD)

        # Send to Google Chat
        response = requests.post(
            CHAT_WEBHOOK_URL,
            json=card_payload,
            headers={"Content-Type": "application/json"}
        )

        if response.status_code != 200:
            return f"Webhook error: {response.text}", 500

        return "Card sent successfully", 200

    except Exception as e:
        return f"Error: {str(e)}", 500