"""
Desafio: Python + Supabase + Z-API.

Busca contatos no Supabase (ate MAX_CONTACTS), personaliza a mensagem
com o nome de cada contato e envia via WhatsApp usando a Z-API.
"""
import logging
import sys

from src.config import load_settings
from src.supabase_client import Contact, fetch_contacts, get_client
from src.zapi_client import ZApiError, send_text_message

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("main")


def build_message(template: str, contact: Contact) -> str:
    return template.replace("<nome_contato>", contact.nome)


def main() -> int:
    try:
        settings = load_settings()
    except RuntimeError as exc:
        logger.error(str(exc))
        return 1

    supabase = get_client(settings.supabase_url, settings.supabase_key)

    try:
        contacts = fetch_contacts(supabase, limit=settings.max_contacts)
    except Exception:
        logger.exception("Erro ao buscar contatos no Supabase.")
        return 1

    if not contacts:
        logger.warning("Nenhum contato encontrado na tabela 'contacts'.")
        return 0

    sucesso, falha = 0, 0
    for contact in contacts:
        mensagem = build_message(settings.message_template, contact)
        try:
            send_text_message(
                instance_id=settings.zapi_instance_id,
                token=settings.zapi_token,
                client_token=settings.zapi_client_token,
                phone=contact.telefone,
                message=mensagem,
            )
            logger.info("Mensagem enviada para %s (%s).", contact.nome, contact.telefone)
            sucesso += 1
        except ZApiError as exc:
            logger.error(str(exc))
            falha += 1

    logger.info("Concluido. Enviadas: %d | Falhas: %d", sucesso, falha)
    return 0 if falha == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
