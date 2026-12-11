"""Parte B - ORM (SQLAlchemy 2.0, padrao Data Mapper).

Demonstra:
  - Insercao vinculada de objetos (1:N)
  - Eager Loading com joinedload (resolve N+1)
  - Log de SQL via echo=True
"""
import os
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, joinedload
from dotenv import load_dotenv

from models import Autor, Livro

load_dotenv()

URL = (
    f"mysql+mysqlconnector://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

# echo=True -> imprime no console todo SQL gerado pelo ORM
engine = create_engine(URL, echo=True, future=True)


def main() -> None:
    with Session(engine) as session:
        # 1) Insercao vinculada de objetos (1:N)
        autor = Autor(nome="Machado de Assis", nacionalidade="Brasileira")
        autor.livros.append(Livro(titulo="Dom Casmurro", ano=1899))
        session.add(autor)
        session.commit()
        print(
            f"\n[Parte B] Autor '{autor.nome}' (id={autor.id}) "
            f"com {len(autor.livros)} livro(s) inserido(s).\n"
        )

        # 2) Eager Loading com joinedload -> resolve N+1
        stmt = (
            select(Livro)
            .options(joinedload(Livro.autor))
            .order_by(Livro.titulo)
        )
        livros = session.scalars(stmt).all()

        print("Titulo | Ano | Autor")
        print("-" * 60)
        for livro in livros:
            print(f"{livro.titulo} | {livro.ano} | {livro.autor.nome}")


if __name__ == "__main__":
    main()
