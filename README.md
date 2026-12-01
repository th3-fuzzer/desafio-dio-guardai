# 🛡️ GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

> **Bootcamp Cibersegurança — DIO**  
> Desafio: *GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades*  
> Baseado em: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)  
> Autor: [th3-fuzzer](https://github.com/th3-fuzzer)

---

## 📌 Objetivo

O **GuardAI** é um agente de IA especializado em **Cibersegurança Defensiva (Blue Team)** e **Análise de Vulnerabilidades**, construído a partir da estrutura base do `dio-agent`.

Seu propósito é atuar como um assistente técnico capaz de revisar trechos de código, configurações e arquiteturas, identificar falhas de segurança, classificar o risco e propor remediações práticas e seguras.

---

## 🧠 Arquitetura do Agente

```
desafio-dio-guardai/
│
├── AGENTS.md                              # Definição principal e regras de inicialização
├── README.md                              # Documentação do projeto
│
├── agent/
│   ├── persona.md                         # Identidade, tom e princípios éticos (Blue Team)
│   └── knowledge/
│       └── seguranca-defensiva.md         # Base conceitual (Tríade CIA, OWASP, Severidade)
│
├── skills/
│   ├── vulnerability-analysis/
│   │   └── SKILL.md                       # Análise de vulnerabilidades e relatório técnico
│   └── security-checklist/
│       └── SKILL.md                       # Checklist de segurança pré-deploy
│
├── examples/
│   ├── app_vulneravel.py                  # Código Python/Flask de exemplo para teste
│   └── relatorio_guardai.md               # Relatório gerado pelo agente
│
└── images/
    ├── 01-teste-codigo-vulneravel.png
    ├── 02-relatorio-analise-parte1.png
    ├── 03-relatorio-analise-parte2.png
    └── 04-checklist-pre-deploy.png
```

### Pilares de Especialização
1. **Persona (`agent/persona.md`):** Define postura ética estritamente defensiva, foco em remediação e comunicação clara (comparando *antes* e *depois*).
2. **Base de Conhecimento (`agent/knowledge/seguranca-defensiva.md`):** Reúne fundamentos da Tríade CIA, categorias do OWASP Top 10 e critérios de severidade (Crítica, Alta, Média, Baixa).
3. **Skills (`skills/`):**
   - `vulnerability-analysis`: Identificação, classificação, impacto, remediação e validação.
   - `security-checklist`: Revisão rápida pré-deploy para aplicações e servidores.

---

## 🖼️ Demonstração Prática

### 1. Código Vulnerável Enviado para Análise
![Código vulnerável enviado para análise](images/01-teste-codigo-vulneravel.png)

### 2. Relatório Técnico Gerado pelo GuardAI (Parte 1)
![Relatório de análise parte 1](images/02-relatorio-analise-parte1.png)

### 3. Relatório Técnico Gerado pelo GuardAI (Parte 2)
![Relatório de análise parte 2](images/03-relatorio-analise-parte2.png)

### 4. Checklist de Segurança Pré-Deploy (`security-checklist`)
![Checklist de segurança pré-deploy](images/04-checklist-pre-deploy.png)

---

## ⚙️ Como Usar no Google Antigravity

1. Baixe ou clone este repositório.
2. Abra a pasta `desafio-dio-guardai` no **Google Antigravity** (ou outro harness compatível com `AGENTS.md`).
3. O agente carregará automaticamente a persona, a base de conhecimento e as skills.
4. Envie um código, configuração ou log e peça uma revisão de segurança — por exemplo:
   > *"Analise este trecho de código Python e me diga quais vulnerabilidades existem e como corrigi-las."*

---

## 📚 Referências

- [DIO Agent — Repositório Base](https://github.com/digitalinnovationone/dio-agent)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK](https://attack.mitre.org/)

---

## 👤 Autor

**th3-fuzzer**  
Bootcamp Cibersegurança — Digital Innovation One (DIO)  
[GitHub](https://github.com/th3-fuzzer)
