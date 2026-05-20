# Cardápio API

API REST para cardápio digital construída com **Django** + **Django REST Framework**.

## Tecnologias

- Python 3.11+
- Django 4.2
- Django REST Framework 3.15
- SimpleJWT — autenticação JWT
- django-filter — filtros avançados
- PostgreSQL (produção) / SQLite (desenvolvimento)
- Gunicorn + WhiteNoise (deploy)

---

## Rodando localmente

### 1. Clone e crie o ambiente virtual

```bash
git clone <url-do-repo>
cd cardapio-api

python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente

```bash
cp .env.example .env
```

Edite `.env` e ajuste as variáveis (o `SECRET_KEY` é obrigatório em produção; em dev o padrão funciona).

### 4. Aplique as migrações e crie o superusuário

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 5. Inicie o servidor

```bash
python manage.py runserver
```

A API estará disponível em `http://127.0.0.1:8000`.

---

## Endpoints

| Método | URL | Descrição | Auth |
|--------|-----|-----------|------|
| `GET` | `/api/categorias/` | Lista categorias | Público |
| `POST` | `/api/categorias/` | Cria categoria | Admin |
| `GET` | `/api/categorias/{id}/` | Detalhe da categoria (com itens) | Público |
| `PUT/PATCH` | `/api/categorias/{id}/` | Atualiza categoria | Admin |
| `DELETE` | `/api/categorias/{id}/` | Remove categoria | Admin |
| `GET` | `/api/categorias/{id}/itens/` | Itens de uma categoria | Público |
| `GET` | `/api/itens/` | Lista itens | Público |
| `POST` | `/api/itens/` | Cria item | Admin |
| `GET` | `/api/itens/{id}/` | Detalhe do item | Público |
| `PUT/PATCH` | `/api/itens/{id}/` | Atualiza item | Admin |
| `DELETE` | `/api/itens/{id}/` | Remove item | Admin |
| `POST` | `/api/token/` | Obtém token JWT | — |
| `POST` | `/api/token/refresh/` | Renova token JWT | — |

### Filtros disponíveis para `/api/itens/`

| Parâmetro | Exemplo | Descrição |
|-----------|---------|-----------|
| `categoria` | `?categoria=1` | Filtra por ID de categoria |
| `categoria_nome` | `?categoria_nome=bebidas` | Filtra por nome parcial |
| `disponivel` | `?disponivel=true` | Somente disponíveis |
| `preco_min` | `?preco_min=10` | Preço mínimo |
| `preco_max` | `?preco_max=50` | Preço máximo |
| `search` | `?search=pizza` | Busca em nome e descrição |
| `ordering` | `?ordering=preco` | Ordenação |

### Autenticação

Obtenha o token:

```http
POST /api/token/
Content-Type: application/json

{
  "username": "admin",
  "password": "sua-senha"
}
```

Use o `access` token em rotas protegidas:

```http
Authorization: Bearer <access_token>
```

---

## Estrutura do projeto

```
cardapio-api/
├── cardapio/          # Configuração Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── menu/              # App principal
│   ├── models.py      # Categoria e Item
│   ├── serializers.py
│   ├── views.py       # ViewSets CRUD
│   ├── filters.py     # Filtros django-filter
│   ├── urls.py
│   └── admin.py
├── media/             # Uploads (não versionado)
├── manage.py
├── requirements.txt
├── Procfile           # Render
├── build.sh           # Script de build (Render)
└── render.yaml        # Configuração IaC do Render
```

---

## Deploy no Render

### Opção A — render.yaml (recomendado)

1. Suba o projeto para um repositório GitHub/GitLab.
2. No Render Dashboard, clique em **New → Blueprint** e aponte para o repositório.
3. O `render.yaml` já configura o web service e o banco PostgreSQL automaticamente.
4. Após o deploy, adicione as variáveis que faltam (especialmente `CORS_ALLOWED_ORIGINS` com a URL do seu front-end na Vercel).
5. Crie o superusuário via **Shell** no Render:
   ```bash
   python manage.py createsuperuser
   ```

### Opção B — Manual

1. Crie um **Web Service** no Render apontando para o repositório.
2. Configure:
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn cardapio.wsgi --log-file -`
   - **Environment:** Python 3
3. Adicione todas as variáveis de ambiente listadas em `.env.example`.
4. Crie um banco **PostgreSQL** no Render e copie a `DATABASE_URL` para as env vars do serviço.

### Variáveis de ambiente no Render

| Variável | Valor |
|----------|-------|
| `SECRET_KEY` | Gere com `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` |
| `DEBUG` | `False` |
| `ALLOWED_HOSTS` | `.onrender.com` |
| `DATABASE_URL` | Gerado automaticamente pelo Render (PostgreSQL) |
| `CORS_ALLOWED_ORIGINS` | URL do front-end na Vercel |

---

## Painel Admin

Acesse `https://<sua-api>.onrender.com/admin/` com o superusuário criado para cadastrar categorias e itens pelo painel visual.
