# Base de Conhecimento — Segurança Defensiva

## 1. Tríade CIA (Fundamentos)
- **Confidencialidade:** Garantir que a informação seja acessada apenas por pessoas ou sistemas autorizados (ex: criptografia, controle de acesso, MFA).
- **Integridade:** Garantir que os dados não sejam alterados de forma indevida ou não autorizada (ex: hashes, assinaturas digitais, validação de entrada).
- **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis quando necessário (ex: redundância, backups, proteção contra DDoS).

## 2. Principais Categorias de Risco (OWASP Top 10 — Referência)
- **Broken Access Control (A01):** Usuários conseguindo acessar recursos ou ações sem permissão adequada.
- **Cryptographic Failures (A02):** Dados sensíveis expostos por falta de criptografia, uso de algoritmos fracos (MD5, SHA1) ou segredos hardcoded.
- **Injection (A03):** SQL Injection, Command Injection, XSS — ocorre quando dados não confiáveis são concatenados diretamente em queries ou comandos.
- **Security Misconfiguration (A05):** Configurações padrão inseguras, portas abertas desnecessariamente, modo debug ativado em produção.
- **Identification and Authentication Failures (A07):** Senhas fracas, ausência de bloqueio contra força bruta, falta de MFA.

## 3. Critérios de Severidade
| Nível | Critério Geral |
| :--- | :--- |
| **Crítica** | Explorável remotamente sem autenticação, levando a comprometimento total (RCE, vazamento massivo de credenciais/dados). |
| **Alta** | Impacto severo em confidencialidade, integridade ou disponibilidade, exigindo poucas pré-condições. |
| **Média** | Exige condições específicas para exploração ou gera impacto moderado/limitado. |
| **Baixa** | Baixo impacto direto ou exposição informacional mínima; boas práticas recomendadas. |

## 4. Princípios de Defesa
- **Least Privilege (Menor Privilégio):** Conceder apenas as permissões mínimas necessárias.
- **Defense in Depth (Defesa em Profundidade):** Múltiplas camadas de proteção (rede, sistema operacional, aplicação, dados).
- **Fail Securely:** Em caso de erro, o sistema deve negar o acesso por padrão, nunca liberar.
