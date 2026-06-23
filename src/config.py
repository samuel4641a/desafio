"""Carrega e valida as variaveis de ambiente do projeto."""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    supabase_url: str
    supabase_key: str
    zapi_instance_id: str
    zapi_token: str
    zapi_client_token: str
    message_template: str
    max_contacts: int


def _require(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Variavel de ambiente obrigatoria ausente: {name}. "
            "Confira seu arquivo .env (use .env.example como base)."
        )
    return value


def load_settings() -> Settings:
    return Settings(
        supabase_url=_require("SUPABASE_URL"),
        supabase_key=_require("SUPABASE_KEY"),
        zapi_instance_id=_require("ZAPI_INSTANCE_ID"),
        zapi_token=_require("ZAPI_TOKEN"),
        zapi_client_token=_require("ZAPI_CLIENT_TOKEN"),
        message_template=os.getenv(
            "MESSAGE_TEMPLATE", "Ola <nome_contato>, tudo bem?"
        ),
        max_contacts=int(os.getenv("MAX_CONTACTS", "3")),
    )
