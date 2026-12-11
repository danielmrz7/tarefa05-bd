"""Modelagem ORM (SQLAlchemy 2.0 - padrao Data Mapper).

Autor 1:N Livro com relacionamento mapeado declarativamente.
"""
from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Autor(Base):
    __tablename__ = "autores"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120))
    nacionalidade: Mapped[str | None] = mapped_column(String(80), nullable=True)

    livros: Mapped[list["Livro"]] = relationship(
        back_populates="autor", cascade="all, delete-orphan"
    )


class Livro(Base):
    __tablename__ = "livros"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(180))
    ano: Mapped[int] = mapped_column(Integer)
    autor_id: Mapped[int] = mapped_column(
        ForeignKey("autores.id", ondelete="CASCADE")
    )

    autor: Mapped[Autor] = relationship(back_populates="livros")
