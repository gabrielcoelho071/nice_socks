from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float, DateTime, ForeignKey
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base, relationship
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

# Configuração do banco de dados
engine = create_engine('sqlite:///BancoSocks.db', connect_args={"check_same_thread": False})
local_session = scoped_session(sessionmaker(bind=engine))

Base = declarative_base()


class Categoria(Base):
    __tablename__ = 'categorias'
    id_categoria = Column(Integer, primary_key=True)
    nome_categoria = Column(String(50), nullable=False, unique=True)

    # Relação com Produto
    produtos = relationship("Produto", back_populates="categoria")

    def __repr__(self):
        return f"<Categoria(nome={self.nome_categoria})>"


class Produto(Base):
    __tablename__ = 'produtos'
    id_produto = Column(Integer, primary_key=True)
    nome_produto = Column(String(50), nullable=False)
    tamanho = Column(String(20))
    marca_produto = Column(String(30))
    custo_produto = Column(Float, nullable=False)
    disponivel = Column(Boolean, default=True)

    id_categoria = Column(Integer, ForeignKey('categorias.id_categoria'))
    categoria = relationship("Categoria", back_populates="produtos")

    # Relações com Venda e Entrada
    vendas = relationship("Venda", back_populates="produto")
    entradas = relationship("Entrada", back_populates="produto")

    def __repr__(self):
        return f"<Produto(nome={self.nome_produto}, marca={self.marca_produto})>"


class Pessoa(Base):
    __tablename__ = 'pessoas'
    id_pessoa = Column(Integer, primary_key=True)
    nome_pessoa = Column(String(50), nullable=False)
    cpf_pessoa = Column(String(14), unique=True)
    cargo = Column(String(30))
    senha = Column(String(128))
    status = Column(Boolean, default=True)

    # Relações
    vendas = relationship("Venda", back_populates="pessoa")
    entradas = relationship("Entrada", back_populates="pessoa")

    def set_senha(self, senha):
        self.senha = generate_password_hash(senha)

    def verificar_senha(self, senha):
        return check_password_hash(self.senha, senha)

    def __repr__(self):
        return f"<Pessoa(nome={self.nome_pessoa}, cargo={self.cargo})>"


class Venda(Base):
    __tablename__ = 'vendas'
    id_venda = Column(Integer, primary_key=True)
    forma_pagamento = Column(String(30))
    quantidade = Column(Integer, nullable=False)
    data_emissao = Column(DateTime, default=datetime.utcnow)

    id_pessoa = Column(Integer, ForeignKey('pessoas.id_pessoa'))
    id_produto = Column(Integer, ForeignKey('produtos.id_produto'))

    pessoa = relationship("Pessoa", back_populates="vendas")
    produto = relationship("Produto", back_populates="vendas")

    def __repr__(self):
        return f"<Venda(id={self.id_venda}, produto={self.id_produto}, quantidade={self.quantidade})>"


class Entrada(Base):
    __tablename__ = 'entradas'
    id_entrada = Column(Integer, primary_key=True)
    nota_fiscal = Column(String(50))
    valor_entrada = Column(Float, nullable=False)
    quantidade = Column(Integer, nullable=False)

    id_pessoa = Column(Integer, ForeignKey('pessoas.id_pessoa'))
    id_produto = Column(Integer, ForeignKey('produtos.id_produto'))

    pessoa = relationship("Pessoa", back_populates="entradas")
    produto = relationship("Produto", back_populates="entradas")

    def __repr__(self):
        return f"<Entrada(id={self.id_entrada}, produto={self.id_produto}, quantidade={self.quantidade})>"


def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == '__main__':
    init_db()
