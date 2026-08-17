#!/usr/bin/env python3

import subprocess
import sys
import time
from urllib.parse import quote


# ============================================================
# FOCA AI - AÇÕES ANDROID
# ============================================================


def executar_comando(comando):
    try:
        resultado = subprocess.run(
            comando,
            capture_output=True,
            text=True
        )

        if resultado.returncode == 0:
            return True

        print("FOCA: o Android recusou a ação.")

        if resultado.stderr:
            print(resultado.stderr)

        return False

    except Exception as erro:
        print(f"FOCA: erro ao executar ação: {erro}")
        return False


# ============================================================
# VOZ
# ============================================================

def falar(texto):
    print(f"FOCA: {texto}")

    try:
        subprocess.run(
            ["termux-tts-speak", texto],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

    except Exception as erro:
        print(f"FOCA: não consegui falar: {erro}")


# ============================================================
# ABRIR APLICATIVO
# ============================================================

def abrir_aplicativo(pacote, nome):

    falar(f"Abrindo {nome}.")

    return executar_comando([
        "am",
        "start",
        "-a",
        "android.intent.action.MAIN",
        "-c",
        "android.intent.category.LAUNCHER",
        "-p",
        pacote
    ])


# ============================================================
# SPOTIFY
# ============================================================

def abrir_spotify():

    return abrir_aplicativo(
        "com.spotify.music",
        "o Spotify"
    )


def pesquisar_spotify(texto):

    falar(f"Pesquisando no Spotify por {texto}.")

    return executar_comando([
        "am",
        "start",
        "-a",
        "android.intent.action.VIEW",
        "-d",
        f"spotify:search:{quote(texto)}"
    ])


# ============================================================
# YOUTUBE
# ============================================================

def abrir_youtube():

    return abrir_aplicativo(
        "com.google.android.youtube",
        "o YouTube"
    )


def pesquisar_youtube(texto):

    falar(f"Pesquisando no YouTube por {texto}.")

    url = (
        "https://www.youtube.com/results?search_query="
        + quote(texto)
    )

    return executar_comando([
        "am",
        "start",
        "-a",
        "android.intent.action.VIEW",
        "-d",
        url
    ])


# ============================================================
# WHATSAPP
# ============================================================

def abrir_whatsapp():

    return abrir_aplicativo(
        "com.whatsapp",
        "o WhatsApp"
    )


# ============================================================
# GOOGLE KEEP / NOTAS
# ============================================================

def abrir_notas():

    return abrir_aplicativo(
        "com.google.android.keep",
        "suas notas"
    )


# ============================================================
# GALERIA
# ============================================================

def abrir_galeria():

    falar("Abrindo sua galeria.")

    return executar_comando([
        "am",
        "start",
        "-a",
        "android.intent.action.VIEW",
        "-t",
        "image/*"
    ])


# ============================================================
# GOOGLE FOTOS
# ============================================================

def abrir_fotos():

    return abrir_aplicativo(
        "com.google.android.apps.photos",
        "o Google Fotos"
    )


# ============================================================
# TELA INICIAL
# ============================================================

def abrir_home():

    falar("Voltando para a tela inicial.")

    return executar_comando([
        "am",
        "start",
        "-a",
        "android.intent.action.MAIN",
        "-c",
        "android.intent.category.HOME"
    ])


# ============================================================
# ESPERAR
# ============================================================

def esperar(segundos):

    falar(f"Aguardando {segundos} segundo(s).")

    time.sleep(segundos)


# ============================================================
# AJUDA
# ============================================================

def mostrar_ajuda():

    print("""
============================================================
FOCA Android Actions
============================================================

spotify
    Abre o Spotify.

spotify-search <texto>
    Pesquisa no Spotify.

youtube
    Abre o YouTube.

youtube-search <texto>
    Pesquisa no YouTube.

whatsapp
    Abre o WhatsApp.

notes
    Abre o Google Keep.

gallery
    Abre a Galeria.

photos
    Abre o Google Fotos.

home
    Volta para a tela inicial.

sleep <segundos>
    Aguarda alguns segundos.

============================================================
""")


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================

def main():

    if len(sys.argv) < 2:
        mostrar_ajuda()
        return

    acao = sys.argv[1].lower()


    if acao == "spotify":

        abrir_spotify()


    elif acao == "spotify-search":

        if len(sys.argv) < 3:
            falar("Informe o que deseja pesquisar no Spotify.")
            return

        texto = " ".join(sys.argv[2:])
        pesquisar_spotify(texto)


    elif acao == "youtube":

        abrir_youtube()


    elif acao == "youtube-search":

        if len(sys.argv) < 3:
            falar("Informe o que deseja pesquisar no YouTube.")
            return

        texto = " ".join(sys.argv[2:])
        pesquisar_youtube(texto)


    elif acao == "whatsapp":

        abrir_whatsapp()


    elif acao == "notes":

        abrir_notas()


    elif acao == "gallery":

        abrir_galeria()


    elif acao == "photos":

        abrir_fotos()


    elif acao == "home":

        abrir_home()


    elif acao == "sleep":

        if len(sys.argv) < 3:
            falar("Informe o tempo de espera.")
            return

        try:
            segundos = float(sys.argv[2])
            esperar(segundos)

        except ValueError:
            falar("O tempo informado não é válido.")


    else:

        falar(f"Não conheço a ação {acao}.")
        mostrar_ajuda()


# ============================================================
# INÍCIO
# ============================================================

if __name__ == "__main__":
    main()
