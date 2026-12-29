<!-- README: apresentação do FOCA_AI, visão multimodal offline, roadmap e status honesto. -->
# FOCA AI 🦭

Assistente de IA **100% offline e multimodal** rodando no próprio celular Android: texto, imagem e voz sem depender de internet depois de baixar os modelos. Privacidade de verdade — nada sai do aparelho.

> **Status: retomado em dezembro de 2026.** O projeto nasceu como experimento de LLM local no Termux, foi pausado e agora volta com uma visão maior. Sendo honesto: hoje o que existe é a base de texto (fase 1). Imagem e voz são roadmap, ainda não funcionam.

## Visão

Uma IA que funciona como as multimodais da nuvem, mas local:

- 💬 **Texto:** conversa em português com modelo local
- 🖼️ **Imagem:** descreve foto e lê texto da imagem
- 🎙️ **Voz:** ouve a pergunta e responde falando
- 🔒 **Offline:** modo avião ligado, tudo no aparelho

## Modelos planejados

| Modalidade | Modelo | Tamanho | Licença |
|---|---|---:|---|
| Texto | Qwen2.5-1.5B-Instruct Q4_K_M (llama.cpp) | ~1,0 GB | Apache-2.0 |
| Imagem | SmolVLM-256M-Instruct + mmproj (llama.cpp) | ~279 MB | Apache-2.0 |
| Voz → texto | Whisper base (whisper.cpp) | ~78–142 MB | MIT |
| Texto → voz | Piper pt_BR-faber-medium | ~63 MB | MIT (voz) |

Aparelho alvo: motorola edge 60 fusion (Dimensity 7300, 8–12 GB de RAM). Regra do projeto: **um modelo grande por vez na memória**.

## Roadmap

- [ ] **Fase 1 — Texto offline:** Qwen2.5-1.5B no Termux via `llama-cli`, conversa em português em modo avião
- [ ] **Fase 2 — Imagem offline:** SmolVLM-256M descrevendo fotos da galeria
- [ ] **Fase 3 — Voz offline:** Whisper transcrevendo + Piper respondendo em voz brasileira
- [ ] **Fase 4 — App unificado:** interface única com texto, foto e voz, sem terminal

## Como funciona hoje (fase 1)

O script `start.sh`:

1. Procura o modelo GGUF em `$HOME/foca-ai/models/qwen2.5-1.5b-instruct-q4_k_m.gguf`.
2. Carrega o prompt de personalidade de `config/personality.txt`.
3. Inicia o `llama-cli` em modo de conversa, com contexto de 2048 tokens.

## Estrutura

```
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

## Limitações honestas

- Modelo pequeno erra: conversa bem para o tamanho, mas não substitui uma IA grande da nuvem.
- Inferência longa esquenta o celular e gasta bateria.
- Visão em português tende a ser mais fraca que em inglês; será testado nas duas línguas.

## Autor

Jayme Santos — estudante de Gestão em TI construindo sistemas e aprendendo IA local na prática.
