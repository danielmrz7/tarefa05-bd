# Tarefa 05 - Acesso a Dados: Driver Direto (DB-API) e ORM

Atividade da 3a Unidade da disciplina **DCT2201 - Banco de Dados** (2026.2).

Compara duas abordagens de persistencia em Python:

- **Parte A** - Acesso direto via driver mysql-connector-python (DB-API), com SQL parametrizado.
- **Parte B** - Mapeamento objeto-relacional com **SQLAlchemy 2.0** (padrao Data Mapper), usando joinedload para resolver o problema N+1.

## Stack

| Item | Tecnologia |
|---|---|
| Linguagem | Python 3.11 |
| SGBD | MariaDB 11 (Docker) |
| Driver direto | mysql-connector-python 9.1 |
| ORM | SQLAlchemy 2.0.36 |

## Estrutura

\\\
.
|-- docker-compose.yml      # Sobe o MariaDB na porta 3307
|-- requirements.txt
|-- .env.example            # Modelo de variaveis de ambiente
|-- sql/
|   |-- 01-schema.sql       # Cria o banco 'biblioteca' e as tabelas
|   +-- 02-user.sql         # Cria o usuario de aplicacao (nao root)
|-- parte_a/
|   +-- acesso_direto.py    # Driver direto + INSERT parametrizado + INNER JOIN
+-- parte_b/
    |-- models.py           # Mapeamento declarativo Autor 1:N Livro
    +-- com_orm.py          # Insercao vinculada + joinedload + echo=True
\\\

## Pre-requisitos

- Python 3.11+
- Docker + Docker Compose

## Como executar

### 1. Subir o banco

\\\ash
docker compose up -d
\\\

Aguarde ~15s na primeira execucao (o MariaDB roda os scripts de \sql/\ automaticamente).

Verifique:

\\\ash
docker exec biblioteca-mariadb mariadb -uapp_biblioteca -pSenhaForte123! biblioteca -e \"SHOW TABLES;\"
\\\

Saida esperada: \utores\, \livros\.

> **Nota:** a porta do host e **3307** (a 3306 pode estar ocupada por outro MariaDB).

### 2. Ambiente Python

\\\powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
\\\

### 3. Parte A - Driver direto

\\\powershell
python parte_a\\acesso_direto.py
\\\

Saida esperada:

\\\
[Parte A] Autor id=2 e livro inseridos com sucesso.

Titulo | Ano | Autor
------------------------------------------------------------
A Hora da Estrela | 1977 | Clarice Lispector
\\\

### 4. Parte B - ORM (SQLAlchemy)

\\\powershell
cd parte_b
python com_orm.py
\\\

O modo \echo=True\ imprime todo o SQL gerado. A consulta principal usa **um unico SELECT com LEFT OUTER JOIN** (Eager Loading via \joinedload\), evitando o problema N+1:

\\\sql
SELECT livros.id, livros.titulo, livros.ano, livros.autor_id,
       autores_1.id AS id_1, autores_1.nome, autores_1.nacionalidade
FROM livros
LEFT OUTER JOIN autores AS autores_1 ON autores_1.id = livros.autor_id
ORDER BY livros.titulo
\\\

Saida esperada:

\\\
Titulo | Ano | Autor
------------------------------------------------------------
A Hora da Estrela | 1977 | Clarice Lispector
Dom Casmurro | 1899 | Machado de Assis
\\\

## Seguranca

- A aplicacao **nao usa root**: o usuario \pp_biblioteca\ tem apenas \SELECT, INSERT, UPDATE, DELETE\ no schema \iblioteca\.
- Todas as instrucoes SQL (Parte A) usam **parametros** (\%s\), protegendo contra SQL Injection.
- No ORM (Parte B), os valores sao enviados como **parametros nomeados** (\%(nome)s\), com a mesma protecao.

## Relatorio

O relatorio tecnico completo (analise comparativa, prevencao de N+1, pros e contras) esta no repositorio da disciplina: \si-tasks/database/20262/danielmrz7/tarefa05.md\.

## Autor

- **Nome:** Daniel Mariz da Silva
- **Matricula:** 20240061296
- **GitHub:** [@danielmrz7](https://github.com/danielmrz7)
