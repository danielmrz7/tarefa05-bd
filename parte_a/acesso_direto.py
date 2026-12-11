"""Parte A - Acesso direto com driver (DB-API / mysql-connector-python).

Demonstra:
  - Conexao com usuario de aplicacao (nao root)
  - INSERT parametrizado (protecao contra SQL Injection)
  - Consulta com INNER JOIN
"""
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def conectar() -> mysql.connector.MySQLConnection:
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 3307)),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )


def main() -> None:
    conn = conectar()
    cur = conn.cursor()
    try:
        # 1) INSERT parametrizado (protege contra SQL Injection)
        cur.execute(
            "INSERT INTO autores (nome, nacionalidade) VALUES (%s, %s)",
            ("Clarice Lispector", "Brasileira"),
        )
        autor_id = cur.lastrowid

        cur.execute(
            "INSERT INTO livros (titulo, ano, autor_id) VALUES (%s, %s, %s)",
            ("A Hora da Estrela", 1977, autor_id),
        )
        conn.commit()
        print(f"[Parte A] Autor id={autor_id} e livro inseridos com sucesso.\n")

        # 2) Consulta com INNER JOIN
        cur.execute(
            '''
            SELECT l.titulo, l.ano, a.nome
              FROM livros l
              INNER JOIN autores a ON a.id = l.autor_id
             ORDER BY l.titulo
            '''
        )
        print("Titulo | Ano | Autor")
        print("-" * 60)
        for titulo, ano, nome in cur.fetchall():
            print(f"{titulo} | {ano} | {nome}")
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    main()
