# WhatsApp Sender — Python + Supabase + Z-API

Envia mensagens de WhatsApp personalizadas para até 3 contatos cadastrados
no Supabase, usando a Z-API (plano gratuito).

## Como funciona

1. Busca até `MAX_CONTACTS` contatos na tabela `contacts` do Supabase.
2. Para cada contato, substitui `<nome_contato>` pelo nome real no template
   da mensagem.
3. Envia a mensagem via Z-API (`POST /send-text`).
4. Loga sucesso/falha de cada envio no console.

## 1. Setup da tabela no Supabase

No SQL Editor do seu projeto Supabase, rode:

```sql
create table contacts (
  id bigint generated always as identity primary key,
  nome text not null,
  telefone text not null,
  created_at timestamptz default now()
);

insert into contacts (nome, telefone) values
  ('Maria', '5511999999999'),
  ('João', '5511988888888'),
  ('Ana', '5511977777777');
```

> O campo `telefone` deve estar no formato aceito pela Z-API:
> DDI + DDD + número, sem espaços ou símbolos (ex: `5511999999999`).

## 2. Variáveis de ambiente

Copie `.env.example` para `.env` e preencha:

```
SUPABASE_URL=https://xxxxxxxx.supabase.co
SUPABASE_KEY=sua-anon-ou-service-key
ZAPI_INSTANCE_ID=sua-instance-id
ZAPI_TOKEN=seu-token-da-instancia
ZAPI_CLIENT_TOKEN=seu-client-token-de-seguranca
MESSAGE_TEMPLATE=Ola <nome_contato>, tudo bem? Esta e uma mensagem de teste do desafio.
MAX_CONTACTS=3
```

- `SUPABASE_URL` / `SUPABASE_KEY`: em Project Settings → API no painel do Supabase.
- `ZAPI_INSTANCE_ID` / `ZAPI_TOKEN`: no painel da sua instância em z-api.io.
- `ZAPI_CLIENT_TOKEN`: em Segurança da instância (Client-Token), na Z-API.
- Antes de enviar, conecte o WhatsApp escaneando o QR code da instância no painel da Z-API.

## 3. Como rodar

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
# edite o .env com suas credenciais

python main.py
```

## Estrutura do projeto

```
.
├── main.py                  # orquestra busca + envio
├── src/
│   ├── config.py             # carrega/valida variáveis de ambiente
│   ├── supabase_client.py    # busca contatos no Supabase
│   └── zapi_client.py        # envia mensagens via Z-API
├── requirements.txt
├── .env.example
└── .gitignore
```

## Tratamento de erros

- Variáveis de ambiente ausentes interrompem a execução com mensagem clara.
- Falha ao buscar contatos no Supabase é logada com stack trace.
- Falha de envio em um contato não interrompe os demais; o resumo final
  mostra quantos envios tiveram sucesso e quantos falharam.
