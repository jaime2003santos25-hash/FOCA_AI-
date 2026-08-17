#!/usr/bin/env python3

import os
import sys
import subprocess
from datetime import datetime

BASE_DIR = os.path.expanduser("~/foca-ai")
MODEL = os.path.join(
    BASE_DIR,
    "models",
    "qwen2.5-1.5b-instruct-q4_k_m.gguf"
)

PERSONALITY = os.path.join(
    BASE_DIR,
    "config",
    "personality.txt"
)

# Permite importar memory.py
sys.path.insert(0, os.path.join(BASE_DIR, "src"))

try:
    import memory
    MEMORIA_ATIVA = True
except Exception as erro:
    MEMORIA_ATIVA = False
    print("Aviso: memória SQLite indisponível:", erro)


# ============================================================
# VOZ
# ============================================================

def falar(texto):
    """Faz a FOCA falar usando o Termux:API."""
    if not texto:
        return

    try:
        subprocess.Popen(
            ["termux-tts-speak", texto],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    except Exception as erro:
        print("Aviso: não foi possível usar a voz:", erro)


# ============================================================
# PERSONALIDADE
# ============================================================

def carregar_personalidade():

    if not os.path.exists(PERSONALITY):

        return """
Você é FOCA AI, uma assistente pessoal local.

FOCA significa:
Flexible Offline Cognitive Assistant.

Responda sempre em português brasileiro.

Seja amigável, clara, objetiva e útil.

Você funciona localmente no Android usando Termux
e um modelo de inteligência artificial local.

Você pode ajudar com:
- programação
- Kotlin
- Java
- Android
- Linux
- Termux
- Python
- Git e GitHub
- desenvolvimento de aplicativos
- estudos
- organização
- explicações
- análise de problemas
- tarefas locais

Não invente capacidades que você não possui.
"""

    with open(PERSONALITY, "r", encoding="utf-8") as arquivo:
        return arquivo.read()


# ============================================================
# MODELO
# ============================================================

def verificar_modelo():

    if not os.path.isfile(MODEL):

        print()
        print("ERRO: modelo Qwen não encontrado.")
        print(MODEL)
        print()

        sys.exit(1)


# ============================================================
# TTS + MEMÓRIA
# ============================================================

def salvar_historico(comando, resposta):

    if not MEMORIA_ATIVA:
        return

    try:
        memory.registrar_historico(comando, resposta)
    except Exception as erro:
        print("Aviso memória:", erro)


# ============================================================
# AÇÕES ANDROID
# ============================================================

def executar_android(comando):

    texto = comando.lower().strip()

    # --------------------------------------------------------
    # SPOTIFY
    # --------------------------------------------------------

    if texto in [
        "abrir spotify",
        "abra o spotify",
        "abre o spotify"
    ]:

        print("FOCA: Abrindo o Spotify.")
        falar("Abrindo o Spotify.")

        try:
            subprocess.Popen(
                ["am", "start", "-n", "com.spotify.music/.MainActivity"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass

        return True


    # --------------------------------------------------------
    # YOUTUBE
    # --------------------------------------------------------

    if texto in [
        "abrir youtube",
        "abra o youtube",
        "abre o youtube"
    ]:

        print("FOCA: Abrindo o YouTube.")
        falar("Abrindo o YouTube.")

        try:
            subprocess.Popen(
                [
                    "am",
                    "start",
                    "-a",
                    "android.intent.action.VIEW",
                    "-d",
                    "https://www.youtube.com"
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass

        return True


    # --------------------------------------------------------
    # WHATSAPP
    # --------------------------------------------------------

    if texto in [
        "abrir whatsapp",
        "abra o whatsapp",
        "abre o whatsapp"
    ]:

        print("FOCA: Abrindo o WhatsApp.")
        falar("Abrindo o WhatsApp.")

        try:
            resultado = subprocess.run(
                [
                    "am",
                    "start",
                    "-n",
                    "com.whatsapp/.Main"
                ],
                capture_output=True,
                text=True
            )

            if "Error" in resultado.stdout or "Error" in resultado.stderr:

                print("FOCA: Não consegui abrir o WhatsApp diretamente.")

        except Exception:
            pass

        return True


    # --------------------------------------------------------
    # GALERIA
    # --------------------------------------------------------

    if texto in [
        "abrir galeria",
        "abra a galeria",
        "abre a galeria"
    ]:

        print("FOCA: Abrindo a galeria.")
        falar("Abrindo a galeria.")

        try:
            subprocess.Popen(
                [
                    "am",
                    "start",
                    "-a",
                    "android.intent.action.VIEW",
                    "-t",
                    "image/*"
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass

        return True


    # --------------------------------------------------------
    # NAVEGADOR
    # --------------------------------------------------------

    if texto in [
        "abrir navegador",
        "abra o navegador",
        "abre o navegador"
    ]:

        print("FOCA: Abrindo o navegador.")
        falar("Abrindo o navegador.")

        try:
            subprocess.Popen(
                [
                    "am",
                    "start",
                    "-a",
                    "android.intent.action.VIEW",
                    "-d",
                    "https://www.google.com"
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass

        return True


    return False


# ============================================================
# PESQUISAS
# ============================================================

def executar_pesquisa(comando):

    texto = comando.strip()

    # YouTube
    if texto.lower().startswith("pesquisar no youtube "):

        pesquisa = texto[len("pesquisar no youtube "):].strip()

        if not pesquisa:
            return True

        print(f"FOCA: Pesquisando no YouTube por {pesquisa}.")

        falar(f"Pesquisando no YouTube por {pesquisa}")

        url = "https://www.youtube.com/results?search_query=" + \
              pesquisa.replace(" ", "+")

        try:
            subprocess.Popen(
                [
                    "am",
                    "start",
                    "-a",
                    "android.intent.action.VIEW",
                    "-d",
                    url
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass

        return True


    # Spotify
    if texto.lower().startswith("pesquisar no spotify "):

        pesquisa = texto[len("pesquisar no spotify "):].strip()

        if not pesquisa:
            return True

        print(f"FOCA: Pesquisando no Spotify por {pesquisa}.")

        falar(f"Pesquisando no Spotify por {pesquisa}")

        url = "spotify:search:" + pesquisa.replace(" ", "%20")

        try:
            subprocess.Popen(
                [
                    "am",
                    "start",
                    "-a",
                    "android.intent.action.VIEW",
                    "-d",
                    url
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass

        return True


    return False


# ============================================================
# MEMÓRIA
# ============================================================

def executar_memoria(comando):

    texto = comando.strip()
    baixo = texto.lower()


    # --------------------------------------------------------
    # ANOTAR
    # --------------------------------------------------------

    if baixo.startswith("anote "):

        nota = texto[6:].strip()

        if not nota:
            print("FOCA: O que você quer que eu anote?")
            falar("O que você quer que eu anote?")
            return True

        if not MEMORIA_ATIVA:

            print("FOCA: A memória SQLite está indisponível.")
            falar("A memória está indisponível.")
            return True

        try:

            memory.adicionar_nota(nota)

            print("FOCA: Anotação salva.")
            print(f"🧠 {nota}")

            falar("Anotação salva.")

        except Exception as erro:

            print("FOCA: Erro ao salvar anotação.")
            print(erro)

        return True


    # --------------------------------------------------------
    # MOSTRAR NOTAS
    # --------------------------------------------------------

    if baixo in [
        "minhas notas",
        "mostrar notas",
        "listar notas",
        "quais são minhas notas",
        "o que eu anotei"
    ]:

        if not MEMORIA_ATIVA:

            print("FOCA: Memória indisponível.")
            return True

        try:

            notas = memory.listar_notas()

            if not notas:

                print("FOCA: Você ainda não possui notas.")
                falar("Você ainda não possui notas.")
                return True

            print()
            print("🧠 MINHAS NOTAS")
            print("=" * 40)

            for nota in notas:

                print(
                    f"{nota['id']} - "
                    f"{nota['texto']} "
                    f"({nota['criada_em']})"
                )

            print("=" * 40)

            falar(f"Você possui {len(notas)} notas.")

        except Exception as erro:

            print("FOCA: Erro ao consultar notas.")
            print(erro)

        return True


    # --------------------------------------------------------
    # APAGAR NOTA
    # --------------------------------------------------------

    if baixo.startswith("apagar nota "):

        numero = texto[len("apagar nota "):].strip()

        try:

            numero = int(numero)

            if memory.apagar_nota(numero):

                print("FOCA: Nota apagada.")
                falar("Nota apagada.")

            else:

                print("FOCA: Não encontrei essa nota.")
                falar("Não encontrei essa nota.")

        except ValueError:

            print("FOCA: Informe o número da nota.")
            falar("Informe o número da nota.")

        return True


    # --------------------------------------------------------
    # STATUS DA MEMÓRIA
    # --------------------------------------------------------

    if baixo in [
        "status da memória",
        "status da memoria",
        "status memória",
        "status memoria"
    ]:

        if MEMORIA_ATIVA:

            memory.mostrar_status()

            falar("Memória SQLite está ativa.")

        else:

            print("FOCA: Memória SQLite está desativada.")
            falar("A memória está desativada.")

        return True


    return False


# ============================================================
# BATERIA
# ============================================================

def consultar_bateria():

    try:

        resultado = subprocess.run(
            ["termux-battery-status"],
            capture_output=True,
            text=True
        )

        print()
        print("🔋 STATUS DA BATERIA")
        print(resultado.stdout)

        return True

    except Exception as erro:

        print("FOCA: Não consegui consultar a bateria.")
        print(erro)

        return True


# ============================================================
# HORA
# ============================================================

def consultar_hora():

    agora = datetime.now()

    resposta = agora.strftime(
        "Agora são %H horas e %M minutos."
    )

    print("FOCA:", resposta)
    falar(resposta)

    return True


# ============================================================
# AJUDA
# ============================================================

def mostrar_ajuda():

    print()
    print("=" * 50)
    print("COMANDOS DA FOCA")
    print("=" * 50)

    print()
    print("🧠 MEMÓRIA")
    print("anote <texto>")
    print("minhas notas")
    print("apagar nota <id>")
    print("status memória")

    print()
    print("📱 ANDROID")
    print("abrir spotify")
    print("abrir youtube")
    print("abrir whatsapp")
    print("abrir galeria")
    print("abrir navegador")

    print()
    print("🔎 PESQUISA")
    print("pesquisar no youtube <texto>")
    print("pesquisar no spotify <texto>")

    print()
    print("🔋 SISTEMA")
    print("bateria")
    print("que horas são?")
    print("ajuda")

    print()
    print("Digite /sair para encerrar.")
    print("=" * 50)
    print()

    return True


# ============================================================
# AÇÕES SIMPLES
# ============================================================

def executar_comando(comando):

    baixo = comando.lower().strip()

    if baixo in [
        "ajuda",
        "help",
        "/ajuda"
    ]:

        return mostrar_ajuda()


    if baixo in [
        "bateria",
        "status da bateria",
        "como está minha bateria"
    ]:

        return consultar_bateria()


    if baixo in [
        "que horas são",
        "que horas sao",
        "qual a hora",
        "horas"
    ]:

        return consultar_hora()


    if executar_memoria(comando):
        return True


    if executar_pesquisa(comando):
        return True


    if executar_android(comando):
        return True


    return False


# ============================================================
# QWEN
# ============================================================

def consultar_qwen(pergunta):

    personalidade = carregar_personalidade()

    prompt = f"""
{personalidade}

Data e hora atual:
{datetime.now().strftime("%d/%m/%Y %H:%M")}

Usuário:
{pergunta}

FOCA:
"""

    try:

        resultado = subprocess.run(
            [
                "llama-cli",
                "-m",
                MODEL,
                "-c",
                "2048",
                "-t",
                "8",
                "--temp",
                "0.7",
                "-p",
                prompt
            ],
            capture_output=True,
            text=True,
            timeout=300
        )

        if resultado.returncode != 0:

            print("Erro ao executar o Qwen:")
            print(resultado.stderr)

            return


        resposta = resultado.stdout.strip()

        print()
        print(resposta)
        print()

        salvar_historico(
            pergunta,
            resposta
        )

        # Voz
        falar(resposta)

    except Exception as erro:

        print("Erro:", erro)


# ============================================================
# PRINCIPAL
# ============================================================

def main():

    verificar_modelo()


    # Inicializa banco
    if MEMORIA_ATIVA:

        try:
            memory.inicializar_banco()
        except Exception as erro:
            print("Aviso: não foi possível inicializar memória:", erro)


    print()
    print("=" * 55)
    print("                    FOCA AI")
    print("              Assistente pessoal local")
    print("=" * 55)

    print()
    print("Modelo:")
    print(MODEL)

    if MEMORIA_ATIVA:
        print("🧠 Memória SQLite: ATIVA")
    else:
        print("🧠 Memória SQLite: INATIVA")

    print("🔊 Voz: ATIVA")

    print()
    print("FOCA pronta.")
    print("Digite /sair para encerrar.")
    print("Digite ajuda para ver os comandos.")
    print()


    while True:

        try:

            pergunta = input("> ").strip()

        except KeyboardInterrupt:

            print()
            print("FOCA encerrada.")
            break


        if not pergunta:
            continue


        if pergunta.lower() in [
            "/sair",
            "/exit",
            "exit"
        ]:

            print("FOCA encerrada.")
            falar("Até logo.")
            break


        # Primeiro tenta comandos locais
        if executar_comando(pergunta):
            continue


        # Se não for comando conhecido,
        # manda para o Qwen
        consultar_qwen(pergunta)


# ============================================================

if __name__ == "__main__":
    main()

