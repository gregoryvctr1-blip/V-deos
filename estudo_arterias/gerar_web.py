#!/usr/bin/env python3
"""Gera web/index.html (versão com interface) a partir da árvore de arterias.py.
Rode de novo sempre que editar a árvore:  python3 gerar_web.py"""
import json, os
import arterias

pasta = os.path.dirname(os.path.abspath(__file__))
dados = json.dumps({"arvore": arterias.AORTA, "segmentos": arterias.SEGMENTOS_AORTA},
                   ensure_ascii=False).replace("</", "<\\/")
with open(os.path.join(pasta, "web", "modelo.html"), encoding="utf-8") as f:
    html = f.read().replace("/*DADOS*/null", dados)
with open(os.path.join(pasta, "web", "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("Gerado: web/index.html  (abra no navegador)")
