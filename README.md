# 🔐 Secure Notes API

**API de notas seguras — clean, modular e com segurança decente.**

Projeto feito pra treinar backend seguro sem complicar a vida.
Arquitetura organizada bonitinha, autenticação separada, modelos desacoplados e testes pra garantir que nada explode.

---

## 🧱 Estrutura do Projeto

```
secure-notes-api/
│── app.py               # cria e configura a API
│── auth/
│   └── auth.py          # autenticação e proteção de rotas
│── database/
│   └── database.py      # conexão e inicialização do banco
│── models/
│   └── models.py        # modelo de Nota (ORM ou manual)
│── static/              # arquivos estáticos (se precisar)
│── templates/           # templates HTML (opcional)
│── tests/
│   ├── __init__.py
│   └── test_notes.py    # testes unitários com Pytest
│── .gitignore
```

Arquitetura separada = paz na mente e mudanças rápidas sem quebrar o resto.

---

## ✨ Funcionalidades

* Criar notas
* Listar notas
* Buscar nota por ID
* Deletar nota
* Autenticação simples (API Key ou JWT — depende da versão que tu implementou)
* Testes unitários com Pytest
* Código modular e legível

---

## 🚀 Como rodar

### 1. Ativar ambiente virtual

```bash
source .venv/Scripts/activate
```

### 2. Instalar dependências

```bash
uv pip install -r requirements.txt
```

### 3. Rodar a API

Se for Flask:

```bash
flask run
```

Ou FastAPI:

```bash
uvicorn app:app --reload
```

---

## 🔐 Autenticação

**API Key (exemplo):**

Header:

```
X-API-Key: sua_chave
```

Ou **JWT**, dependendo do que você configurou.

---

## 📌 Endpoints

### **POST /notes**

Cria uma nova nota.

### **GET /notes**

Retorna todas as notas.

### **GET /notes/{id}**

Busca uma nota específica.

### **DELETE /notes/{id}**

Remove nota.

---

## 🧪 Testes

Rodar tudo:

```bash
pytest -v
```

---

## 🧠 Por que esse projeto existe?

Backend é pesado, mas segurança é necessária — e esse projeto é o playground perfeito pra praticar:

* arquitetura clean
* segurança básica
* padrões REST
* testes
* modularização

Sem dor de cabeça, sem acoplamento, sem bagunça.

---

## ⭐ Se curtir, deixa aquela star (vou fingir que tô acostumada) ✨

---

