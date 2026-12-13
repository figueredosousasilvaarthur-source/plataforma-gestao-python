
import sqlite3
from pathlib import Path

CAMINHO_BANCO = Path(__file__).resolve().parent / "plataforma.db"


def conectar(caminho_banco=None):
    caminho = Path(caminho_banco) if caminho_banco else CAMINHO_BANCO

    conexao = sqlite3.connect(caminho)
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao


def criar_tabelas(caminho_banco=None):
    conexao = conectar(caminho_banco)

    try:
        conexao.executescript("""
            CREATE TABLE IF NOT EXISTS contas (
                numero TEXT PRIMARY KEY,
                titular TEXT NOT NULL,
                saldo REAL NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS movimentacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conta_numero TEXT NOT NULL,
                tipo TEXT NOT NULL,
                valor REAL NOT NULL,
                data DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (conta_numero)
                    REFERENCES contas(numero)
            );

            CREATE TABLE IF NOT EXISTS veiculos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                marca TEXT NOT NULL,
                modelo TEXT NOT NULL,
                ano INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT DEFAULT '',
                concluida INTEGER NOT NULL DEFAULT 0
            );
        """)

        conexao.commit()

    finally:
        conexao.close()
