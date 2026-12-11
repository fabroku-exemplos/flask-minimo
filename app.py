"""App Flask mínimo para o Fabroku."""
import platform

from flask import Flask, jsonify

app = Flask(__name__)


@app.get('/')
def inicio():
    return f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Olá, Fabroku</title>
<body style="font-family:system-ui;background:#11111f;color:#eee;display:grid;place-items:center;min-height:100vh;margin:0">
<main style="text-align:center"><h1>Olá, Fabroku 👋</h1><p>Flask no Python {platform.python_version()}.</p></main></body></html>'''


@app.get('/saude')
def saude():
    return jsonify(ok=True)
