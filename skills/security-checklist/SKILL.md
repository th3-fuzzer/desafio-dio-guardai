---
name: security-checklist
description: Executa um checklist rápido de segurança pré-deploy para aplicações web, APIs e servidores.
---

# Skill: Checklist de Segurança Pré-Deploy

Use esta skill quando o usuário pedir para revisar se uma aplicação, servidor ou projeto está pronto para ir para produção com segurança.

## Itens de Verificação

1. **Segredos e Credenciais:**
   - Nenhuma chave de API, senha ou token hardcoded no código.
   - Arquivo `.env` listado no `.gitignore`.

2. **Configurações de Produção:**
   - Modo `DEBUG` desativado.
   - Mensagens de erro genéricas para o usuário final (sem stack trace exposto).

3. **Transporte e Rede:**
   - HTTPS obrigatório (TLS configurado).
   - Apenas portas necessárias expostas no firewall.

4. **Controle de Acesso:**
   - Princípio do Menor Privilégio aplicado em usuários, bancos de dados e containers.
   - Autenticação e autorização verificadas em todas as rotas sensíveis.

5. **Dependências e Logs:**
   - Dependências atualizadas (sem vulnerabilidades críticas conhecidas).
   - Logs de auditoria ativos sem registrar senhas ou tokens em texto puro.

## Formato de Saída
Apresente o resultado em tabela com status (`[ ] Verificar` ou `[x] OK`) e recomendações objetivas para cada item pendente.
