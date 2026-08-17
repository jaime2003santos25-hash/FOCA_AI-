#!/data/data/com.termux/files/usr/bin/bash

MODEL="$HOME/foca-ai/models/qwen2.5-1.5b-instruct-q4_k_m.gguf"
PERSONALITY="$HOME/foca-ai/config/personality.txt"

echo "========================================"
echo "        FOCA AI - Inicializando"
echo "========================================"
echo
echo "Modelo:"
echo "$MODEL"
echo

if [ ! -f "$MODEL" ]; then
    echo "ERRO: modelo não encontrado!"
    exit 1
fi

if [ ! -f "$PERSONALITY" ]; then
    echo "ERRO: personalidade não encontrada!"
    exit 1
fi

echo "Modelo encontrado."
echo "Personalidade carregada."
echo "Iniciando FOCA AI..."
echo

SYSTEM_PROMPT=$(cat "$PERSONALITY")

exec llama-cli \
    -m "$MODEL" \
    -c 2048 \
    -t 8 \
    --temp 0.7 \
    --system-prompt "$SYSTEM_PROMPT" \
    -cnv
