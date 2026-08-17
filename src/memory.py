#!/usr/bin/env python3

import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path.home() / "foca-ai"
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "foca.db"


def conectar():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    conexao = sqlite3.connect(DB_PATH)
    conexao.row_factory = sqlite3.Row

    return conexao


def inicializar_banco():
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            texto TEXT NOT NULL,
            criada_em TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            comando TEXT NOT NULL,
            resposta TEXT,
            criado_em TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memoria (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chave TEXT UNIQUE NOT NULL,
            valor TEXT NOT NULL,
            atualizado_em TEXT NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()


def adicionar_nota(texto):
    inicializar_banco()

    conexao = conectar()

    agora = datetime.now().isoformat(timespec="seconds")

    conexao.execute(
        "INSERT INTO notas (texto, criada_em) VALUES (?, ?)",
        (texto, agora)
    )

    conexao.commit()
    conexao.close()

    return True


def listar_notas():
    inicializar_banco()

    conexao = conectar()

    cursor = conexao.execute("""
        SELECT id, texto, criada_em
        FROM notas
        ORDER BY id DESC
    """)

    notas = cursor.fetchall()

    conexao.close()

    return notas


def apagar_nota(numero):
    inicializar_banco()

    conexao = conectar()

    cursor = conexao.execute(
        "DELETE FROM notas WHERE id = ?",
        (numero,)
    )

    removidas = cursor.rowcount

    conexao.commit()
    conexao.close()

    return removidas > 0


def salvar_memoria(chave, valor):
    inicializar_banco()

    conexao = conectar()

    agora = datetime.now().isoformat(timespec="seconds")

    conexao.execute("""
        INSERT INTO memoria (chave, valor, atualizado_em)
        VALUES (?, ?, ?)
        ON CONFLICT(chave)
        DO UPDATE SET
            valor = excluded.valor,
            atualizado_em = excluded.atualizado_em
    """, (chave, valor, agora))

    conexao.commit()
    conexao.close()


def buscar_memoria(chave):
    inicializar_banco()

    conexao = conectar()

    cursor = conexao.execute(
        "SELECT valor FROM memoria WHERE chave = ?",
        (chave,)
    )

    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return resultado["valor"]

    return None


def registrar_historico(comando, resposta):
    inicializar_banco()

    conexao = conectar()

    agora = datetime.now().isoformat(timespec="seconds")

    conexao.execute("""
        INSERT INTO historico
        (comando, resposta, criado_em)
        VALUES (?, ?, ?)
    """, (comando, resposta, agora))

    conexao.commit()
    conexao.close()


def mostrar_status():
    inicializar_banco()

    conexao = conectar()

    notas = conexao.execute(
        "SELECT COUNT(*) AS total FROM notas"
    ).fetchone()["total"]

    historico = conexao.execute(
        "SELECT COUNT(*) AS total FROM historico"
    ).fetchone()["total"]

    memorias = conexao.execute(
        "SELECT COUNT(*) AS total FROM memoria"
    ).fetchone()["total"]

    conexao.close()

    print("================================")
    print("FOCA - MEMORIA SQLITE")
    print("================================")
    print(f"Banco: {DB_PATH}")
    print(f"Notas: {notas}")
    print(f"Histórico: {historico}")
    print(f"Memórias: {memorias}")
    print("================================")


if __name__ == "__main__":
    inicializar_banco()

    print("FOCA: banco SQLite inicializado.")
    print()

    mostrar_status()
