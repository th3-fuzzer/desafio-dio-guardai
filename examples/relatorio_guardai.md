## 🛡️ Relatório de Análise — GuardAI

**Arquivo analisado:** `examples/app_vulneravel.py`

### Resumo Executivo
- Total de achados: **2** (Crítica: **1**, Alta: **1**, Média: **0**, Baixa: **0**)

---

### Achado #1: SQL Injection (Injeção de SQL)
- **Severidade:** Crítica
- **Referência:** OWASP A03:2021 — Injection | CWE-89
- **Descrição:** O parâmetro `username` recebido via `request.args.get("name")` é concatenado diretamente na string da consulta SQL (`f"SELECT * FROM users WHERE username = '{username}'"`), sem sanitização ou parametrização.
- **Impacto (CIA):** Comprometimento total de **Confidencialidade** e **Integridade** — um atacante pode extrair toda a base de dados, contornar autenticação ou alterar registros.
- **Remediação:** Utilizar consultas parametrizadas (*Prepared Statements*):
  ```python
  cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
  ```
- **Validação:** Testar o endpoint enviando caracteres especiais (como `' OR '1'='1`) e confirmar que são tratados como texto literal, sem alterar a lógica da consulta.

---

### Achado #2: Credencial / Segredo Hardcoded no Código-Fonte
- **Severidade:** Alta
- **Referência:** OWASP A02:2021 — Cryptographic Failures | CWE-798
- **Descrição:** A chave `API_SECRET` está escrita diretamente no código-fonte. Caso o código seja publicado no GitHub ou acessado por terceiros, o segredo fica exposto.
- **Impacto (CIA):** Perda de **Confidencialidade** — terceiros podem usar a chave exposta para acessar serviços ou APIs em nome da aplicação.
- **Remediação:** Carregar segredos a partir de variáveis de ambiente:
  ```python
  import os
  API_SECRET = os.environ.get("API_SECRET")
  ```
- **Validação:** Verificar se nenhuma chave sensível permanece no histórico do repositório e confirmar que a variável está configurada no ambiente de execução (`.env` fora do Git).
