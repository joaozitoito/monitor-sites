# Monitor de sites com alerta no Discord

## 1. Sobre o Projeto e Problema Resolvido
Conferir à mão se os sites que cuido estão no ar é repetitivo, e uma queda pode passar horas despercebida.
O script confere sozinho e avisa no Discord quando um site cai ou volta.

**Ganho prático:** não preciso mais abrir site por site, e fico sabendo de uma queda em segundos, pelo celular, em vez de descobrir quando um cliente reclama.

## 2. Arquitetura e Fluxo
```mermaid
flowchart LR
  A[Gatilho: a cada INTERVALO segundos] --> B[Lê sites.json]
  B --> C[GET HTTPS em cada site]
  C --> D{Status mudou?}
  D -- sim --> E[POST no Webhook do Discord]
  D -- não --> A
```
Ao iniciar, o script também envia ao Discord um resumo com o status de todos os sites.

## 3. Tecnologias e APIs
Python 3, `requests`, `python-dotenv`, HTTP/HTTPS, JSON, Webhook do Discord.

## 4. Pré-requisitos e Como Executar
1. Instale o Python 3.10+ e clone o repositório:
   ```
   git clone https://github.com/joaozitoito/monitor-sites.git
   cd monitor-sites
   ```
2. `pip install -r requirements.txt`
3. No Discord: Configurações do canal > Integrações > Webhooks > copie a URL.
4. Copie `.env.example` para `.env` e cole a URL.
5. Ajuste os sites em `sites.json` e rode `python monitor.py` (Ctrl+C para parar). Teste: `python test_monitor.py`.

## 5. Demonstração
1. Monitor iniciado no terminal, com os 4 sites no ar:

![Monitor iniciado no terminal, com os 4 sites no ar](prints/1-terminal.png)

2. Resumo inicial enviado ao Discord:

![Resumo inicial enviado ao Discord](prints/2-discord-inicio.png)

3. Teste: pausei o projeto do portfólio na Vercel:

![Teste: pausei o projeto do portfólio na Vercel](prints/3-vercel-pausado.png)

4. O portfólio passa a responder HTTP 503:

![O portfólio passa a responder HTTP 503](prints/4-site-503.png)

5. O monitor detecta e avisa a queda no Discord:

![O monitor detecta e avisa a queda no Discord](prints/5-discord-queda.png)

6. Retomei o projeto na Vercel:

![Retomei o projeto na Vercel](prints/6-vercel-retomado.png)

7. O portfólio (joaovitorgoes-portfolio.vercel.app) volta ao ar:

![O portfólio volta ao ar](prints/7-site-de-volta.png)

8. O monitor avisa que o site voltou:

![O monitor avisa que o site voltou](prints/8-discord-volta.png)

## 6. Melhorias Futuras
- Salvar histórico de quedas.
- Avisar quando o certificado SSL estiver perto de vencer.
- Rodar 24h em um servidor.

## Requisitos da disciplina
| Requisito | Onde está |
|---|---|
| 1. Motor em Python | `monitor.py` |
| 2. Duas integrações | sites via HTTPS + Webhook do Discord |
| 3. Dados estruturados | `sites.json`, `precisa_avisar()` e payload JSON |
| 4. Credenciais seguras | URL do webhook (contém token) no `.env`, fora do Git |
| 5. Gatilho e ação | laço agendado em `main()`; alerta em `avisar()` |
| 6. Tratamento de erros | timeout, status HTTP e try/except |
