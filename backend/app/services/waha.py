import os
import time
import random
import logging

import requests


logger = logging.getLogger(__name__)


WAHA_URL = os.getenv(
    "WAHA_URL",
    "http://waha:3000"
)

WAHA_API_KEY = os.getenv("WAHA_API_KEY")


HEADERS = {
    "Content-Type": "application/json",
    "X-Api-Key": WAHA_API_KEY
}


def send_typing(chat_id: str):

    try:

        payload = {
            "session": "default",
            "chatId": chat_id,
            "state": "composing"
        }

        requests.post(
            f"{WAHA_URL}/api/sendPresence",
            json=payload,
            headers=HEADERS,
            timeout=15
        )

    except Exception as e:

        logger.error(
            f"Erro send_typing: {str(e)}"
        )


def stop_typing(chat_id: str):

    try:

        payload = {
            "session": "default",
            "chatId": chat_id,
            "state": "paused"
        }

        requests.post(
            f"{WAHA_URL}/api/sendPresence",
            json=payload,
            headers=HEADERS,
            timeout=15
        )

    except Exception as e:

        logger.error(
            f"Erro stop_typing: {str(e)}"
        )


def send_text(
    chat_id: str,
    text: str,
    simulate_typing: bool = True
):

    try:

        if simulate_typing:

            send_typing(chat_id)

            delay = random.randint(2, 5)

            time.sleep(delay)

        payload = {
            "session": "default",
            "chatId": chat_id,
            "text": text
        }

        response = requests.post(
            f"{WAHA_URL}/api/sendText",
            json=payload,
            headers=HEADERS,
            timeout=30
        )

        if simulate_typing:
            stop_typing(chat_id)

        return response.json()

    except Exception as e:

        logger.error(
            f"Erro send_text: {str(e)}"
        )

        return {
            "success": False,
            "error": str(e)
        }


def enviar_mensagem(
    telefone: str,
    mensagem: str
):

    return send_text(
        chat_id=telefone,
        text=mensagem,
        simulate_typing=True
    )