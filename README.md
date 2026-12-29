# FOCA AI

Experimento de assistente de IA **local e offline** rodando no Android via Termux, com um modelo de linguagem executado no próprio aparelho (llama.cpp / `llama-cli`).

> **Status: pausado.** O projeto foi um experimento de estudo e não está em desenvolvimento ativo. Fica registrado como referência de como rodar um LLM local no celular.

## Como funciona

O script `start.sh`:

1. Procura o modelo GGUF em `$HOME/foca-ai/models/qwen2.5-1.5b-instruct-q4_k_m.gguf`.
2. Carrega o prompt de personalidade de `config/personality.txt`.
3. Inicia o `llama-cli` em modo de conversa, com contexto de 2048 tokens.

## Estrutura

```text
.
├── start.sh                 # inicialização no Termux
├── config/
│   └── personality.txt      # prompt de personalidade do assistente
└── src/
    ├── foca.py              # lógica principal do experimento
    ├── memory.py            # memória local
    └── android_actions.py   # ações no Android
```

## Pré-requisitos

- Android com Termux instalado
- `llama-cli` (llama.cpp) disponível no Termux
- Modelo GGUF baixado localmente (arquivos `.gguf` não são versionados)
- Estrutura esperada em `$HOME/foca-ai/` conforme o `start.sh`

## Autor

Jayme Santos — experimento de estudo com IA local.
