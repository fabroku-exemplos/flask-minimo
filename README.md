# Flask mínimo

App [Flask](https://flask.palletsprojects.com) servido pelo gunicorn, pronto para o [Fabroku](https://docs.fabroku.fabricadesoftware.ifc.edu.br).

| Arquivo | Para quê |
|---|---|
| `requirements.txt` | Dependências; o Fabroku detecta Python por ele |
| `.python-version` | Versão do Python |
| `Procfile` | `web: gunicorn app:app` (arquivo `app.py`, variável `app`) |

## No Fabroku

**Novo app** → este repositório, branch `main` → **Deploy App**. Não precisa de variável.

## Local

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
flask --app app run
```
