"""Monitor de sites v2: confere se estão no ar e avisa no Discord."""
import json
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv(encoding="utf-8-sig")  # utf-8-sig: aceita o .env salvo pelo Bloco de Notas


def checar(url):
    """Acessa o site e devolve (online, detalhe)."""
    try:
        r = requests.get(url, timeout=10)
    except requests.RequestException as erro:  # timeout, DNS, certificado SSL, sem conexão
        return False, type(erro).__name__
    tempo = r.elapsed.total_seconds()
    return r.status_code < 400, f"HTTP {r.status_code} em {tempo:.2f}s"


def precisa_avisar(anterior, online):
    """Avisa quando o status muda. Na primeira checagem, só se estiver fora."""
    if anterior is None:
        return not online
    return anterior != online


def avisar(texto):
    """Envia para o Discord. Devolve False se falhar, para tentar de novo depois."""
    try:
        r = requests.post(
            os.environ["DISCORD_WEBHOOK"].strip(),
            json={"content": texto},
            headers={"User-Agent": "monitor-sites (python)"},  # o Discord pode recusar o agente padrão
            timeout=10,
        )
    except requests.RequestException as erro:
        print("Falha ao avisar no Discord:", type(erro).__name__)
        return False
    if r.status_code >= 400:
        # mostra o código e a resposta do Discord, nunca a URL (ela contém o token)
        print(f"Discord recusou ({r.status_code}): {r.text[:200]}")
        return False
    print("-> enviado ao Discord")
    return True


def ciclo(sites, status):
    """Checa todos os sites. Devolve as linhas de resultado."""
    linhas = []
    for site in sites:
        online, detalhe = checar(site["url"])
        texto = f"{'✅ NO AR' if online else '❌ FORA DO AR'}: {site['nome']} ({detalhe})"
        print(texto)
        linhas.append(texto)
        if precisa_avisar(status.get(site["url"]), online) and not avisar(texto):
            continue  # não guarda o status: tenta avisar de novo no próximo ciclo
        status[site["url"]] = online
    return linhas


def ler_sites():
    with open("sites.json", encoding="utf-8-sig") as f:
        return json.load(f)


def main():
    if not os.getenv("DISCORD_WEBHOOK", "").startswith("https://"):
        raise SystemExit("Configure DISCORD_WEBHOOK no arquivo .env (veja o .env.example).")
    intervalo = int(os.getenv("INTERVALO", "60"))
    status = {}  # shortcut: fica só na memória; salvar em arquivo se precisar de histórico

    linhas = ciclo(ler_sites(), status)
    avisar("🟢 Monitor iniciado\n" + "\n".join(linhas))  # resumo inicial: prova que o Discord está ok
    while True:  # gatilho: agendamento a cada INTERVALO segundos
        time.sleep(intervalo)
        ciclo(ler_sites(), status)  # relê o arquivo: dá para editar com o script rodando


if __name__ == "__main__":
    main()
