# Monitor de sites com alerta no Discord

## 1. Sobre o Projeto e Problema Resolvido
Conferir à mão se os sites que cuido estão no ar é repetitivo, e uma queda pode passar horas despercebida.
O script confere sozinho e avisa no Discord quando um site cai ou volta.

## 2. Arquitetura e Fluxo
```mermaid
flowchart LR
  A[Gatilho: a cada INTERVALO segundos] --> B[Lê sites.json]
  B --> C[GET HTTPS em cada site]
  C --> D{Status mudou?}
  D -- sim --> E[POST no Webhook do Discord]
  D -- não --> A
```

## 3. Tecnologias e APIs
Python 3, `requests`, `python-dotenv`, HTTP/HTTPS, JSON, Webhook do Discord.

## 4. Pré-requisitos e Como Executar
1. Python 3.10+. Clone o repositório e entre na pasta.
2. `pip install -r requirements.txt`
3. No Discord: Configurações do canal > Integrações > Webhooks > copie a URL.
4. Copie `.env.example` para `.env` e cole a URL.
5. Ajuste os sites em `sites.json` e rode `python monitor.py` (Ctrl+C para parar). Teste: `python test_monitor.py`.

## 5. Demonstração
1. Monitor iniciado no terminal:

![Terminal](prints/1-terminal.png)

2. Resumo inicial no Discord:

![Resumo no Discord](prints/2-discord-inicio.png)

3. Site tirado do ar (alerta de queda):

![Alerta de queda](prints/3-discord-queda.png)

4. Site de volta (alerta de retorno):

![Alerta de volta](prints/4-discord-volta.png)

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
