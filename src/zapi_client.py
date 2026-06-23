"""Envio de mensagens de texto via Z-API."""
import logging

import requests

logger = logging.getLogger(__name__)

ZAPI_BASE_URL = "https://api.z-api.io"
TIMEOUT_SECONDS = 15


class ZApiError(Exception):
    """Erro ao chamar a Z-API."""


def send_text_message(
    instance_id: str,
    token: str,
    client_token: str,
    phone: str,
    message: str,
) -> dict:
    """Envia uma mensagem de texto via Z-API.

    Documentacao: https://developer.z-api.io/message/send-message-text
    """
    url = f"{ZAPI_BASE_URL}/instances/{instance_id}/token/{token}/send-text"
    headers = {"Client-Token": client_token, "Content-Type": "application/json"}
    payload = {"phone": phone, "message": message}

    try:
        response = requests.post(
            url, json=payload, headers=headers, timeout=TIMEOUT_SECONDS
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        raise ZApiError(f"Falha ao enviar mensagem para {phone}: {exc}") from exc

    return response.json()
