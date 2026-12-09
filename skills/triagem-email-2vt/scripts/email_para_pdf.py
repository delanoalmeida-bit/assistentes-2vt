#!/usr/bin/env python3
"""Gera o PDF de uma mensagem de e-mail (cabeçalho + corpo) com o Chrome headless.

Uso: python3 email_para_pdf.py mensagem.json saida.pdf
O JSON tem: remetente, remetente_nome, para (lista), cc (lista), data_iso (UTC),
assunto, html (corpo HTML; opcional) ou texto (corpo em texto), anexos (lista de nomes).
"""
import html
import json
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone, timedelta
from pathlib import Path

BRT = timezone(timedelta(hours=-3))


def limpar_html(corpo: str) -> str:
    corpo = re.sub(r"(?is)<(script|iframe|object|embed)[^>]*>.*?</\1>", "", corpo)
    corpo = re.sub(r"(?is)<meta[^>]*>", "", corpo)
    # Imagens remotas ou embutidas (cid:, logotipos de assinatura) não são carregadas.
    corpo = re.sub(r'(?is)<img[^>]+src="(?!data:)[^"]*"[^>]*>', "", corpo)
    m = re.search(r"(?is)<body[^>]*>(.*)</body>", corpo)
    return m.group(1) if m else corpo


def main(entrada: str, saida: str) -> None:
    d = json.loads(Path(entrada).read_text(encoding="utf-8"))
    data = datetime.fromisoformat(d["data_iso"].replace("Z", "+00:00")).astimezone(BRT)
    esc = html.escape
    rem = f'{esc(d.get("remetente_nome") or "")} &lt;{esc(d["remetente"])}&gt;'
    linhas = [("De", rem), ("Para", esc(", ".join(d.get("para", []))))]
    if d.get("cc"):
        linhas.append(("Cc", esc(", ".join(d["cc"]))))
    linhas.append(("Data", data.strftime("%d/%m/%Y %H:%M") + " (horário de Brasília)"))
    linhas.append(("Assunto", esc(d.get("assunto", ""))))
    if d.get("anexos"):
        linhas.append(("Anexos", "<br>".join(esc(a) for a in d["anexos"])))
    cab = "".join(f"<tr><th>{k}:</th><td>{v}</td></tr>" for k, v in linhas)
    corpo = limpar_html(d["html"]) if d.get("html") else f'<pre>{esc(d.get("texto", ""))}</pre>'
    doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
    @page {{ size: A4; margin: 18mm 16mm; }}
    body {{ font-family: Arial, Helvetica, sans-serif; font-size: 11pt; color: #000; }}
    .topo {{ font-size: 9pt; color: #444; border-bottom: 1px solid #999; padding-bottom: 4px; margin-bottom: 10px; }}
    h1 {{ font-size: 14pt; margin: 0 0 8px; }}
    table {{ border-collapse: collapse; margin-bottom: 12px; }}
    th {{ text-align: left; vertical-align: top; padding: 2px 10px 2px 0; white-space: nowrap; }}
    td {{ padding: 2px 0; }}
    .corpo {{ border-top: 1px solid #999; padding-top: 10px; }}
    pre {{ white-space: pre-wrap; font-family: inherit; }}
    </style></head><body>
    <div class="topo">E-mail institucional da 2ª Vara do Trabalho de São Luís (vt2slz@trt16.jus.br)</div>
    <h1>{esc(d.get("assunto", ""))}</h1>
    <table>{cab}</table>
    <div class="corpo">{corpo}</div>
    </body></html>"""
    with tempfile.TemporaryDirectory() as tmp:
        arq = Path(tmp) / "msg.html"
        arq.write_text(doc, encoding="utf-8")
        subprocess.run(
            ["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
             "--no-pdf-header-footer", f"--print-to-pdf={saida}", arq.as_uri()],
            check=True, capture_output=True, timeout=120,
        )


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
