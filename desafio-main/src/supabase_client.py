"""Acesso a tabela de contatos no Supabase."""
import logging
from dataclasses import dataclass

from supabase import Client, create_client

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Contact:
    id: int
    nome: str
    telefone: str


def get_client(supabase_url: str, supabase_key: str) -> Client:
    return create_client(supabase_url, supabase_key)


def fetch_contacts(client: Client, limit: int) -> list[Contact]:
    """Busca ate `limit` contatos na tabela `contacts`, ordenados por id."""
    response = (
        client.table("contacts")
        .select("id, nome, telefone")
        .order("id")
        .limit(limit)
        .execute()
    )

    rows = response.data or []
    contacts = [
        Contact(id=row["id"], nome=row["nome"], telefone=row["telefone"])
        for row in rows
        if row.get("telefone")
    ]

    logger.info("Contatos encontrados no Supabase: %d", len(contacts))
    return contacts
