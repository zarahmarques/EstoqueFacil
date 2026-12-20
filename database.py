
import sqlite3
from pathlib import Path
from contextlib import contextmanager

DB_PATH = Path(__file__).parent / "estoque.db"


@contextmanager
def conectar():
    conexao = sqlite3.connect(DB_PATH)
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")

    try:
        yield conexao
        conexao.commit()
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()


def inicializar_banco():
    with conectar() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                referencia TEXT,
                genero TEXT NOT NULL,
                faixa_etaria TEXT NOT NULL,
                segmento TEXT NOT NULL,
                tipo_peca TEXT NOT NULL DEFAULT 'Geral',
                modelo TEXT NOT NULL,
                tamanho TEXT,
                cor TEXT,
                quantidade INTEGER NOT NULL DEFAULT 0,
                estoque_minimo INTEGER NOT NULL DEFAULT 5,
                ativo INTEGER NOT NULL DEFAULT 1,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Verifica se a coluna tipo_peca já existe.
        colunas = conexao.execute(
            "PRAGMA table_info(produtos)"
        ).fetchall()

        nomes_colunas = [coluna["name"] for coluna in colunas]

        # Atualiza bancos criados com a versão anterior do sistema.
        if "tipo_peca" not in nomes_colunas:
            conexao.execute("""
                ALTER TABLE produtos
                ADD COLUMN tipo_peca TEXT NOT NULL DEFAULT 'Geral'
            """)

            # Preserva a classificação antiga como tipo de peça.
            conexao.execute("""
                UPDATE produtos
                SET tipo_peca = segmento,
                    segmento = 'Geral'
            """)

        # Verifica se a coluna ativo já existe.
        colunas = conexao.execute(
            "PRAGMA table_info(produtos)"
        ).fetchall()

        nomes_colunas = [coluna["name"] for coluna in colunas]

        if "ativo" not in nomes_colunas:
            conexao.execute("""
                ALTER TABLE produtos
                ADD COLUMN ativo INTEGER NOT NULL DEFAULT 1
            """)

        conexao.execute("""
            CREATE TABLE IF NOT EXISTS movimentacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto_id INTEGER NOT NULL,
                tipo TEXT NOT NULL,
                quantidade INTEGER NOT NULL,
                observacao TEXT,
                data_movimentacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (produto_id) REFERENCES produtos(id),
                CHECK (tipo IN ('ENTRADA', 'SAIDA')),
                CHECK (quantidade > 0)
            )
        """)


def cadastrar_produto(
    nome, referencia, genero, faixa_etaria,
    segmento, tipo_peca, modelo, tamanho, cor,
    quantidade, estoque_minimo
):
    if quantidade < 0 or estoque_minimo < 0:
        raise ValueError("As quantidades não podem ser negativas.")

    with conectar() as conexao:
        cursor = conexao.execute("""
            INSERT INTO produtos (
                nome, referencia, genero, faixa_etaria,
                segmento, tipo_peca, modelo, tamanho,
                cor, quantidade, estoque_minimo
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            nome, referencia, genero, faixa_etaria,
            segmento, tipo_peca, modelo, tamanho,
            cor, quantidade, estoque_minimo
        ))

        produto_id = cursor.lastrowid

        if quantidade > 0:
            conexao.execute("""
                INSERT INTO movimentacoes
                (produto_id, tipo, quantidade, observacao)
                VALUES (?, 'ENTRADA', ?, 'Estoque inicial')
            """, (produto_id, quantidade))

        return produto_id


def listar_produtos():
    with conectar() as conexao:
        return conexao.execute("""
            SELECT * FROM produtos
            WHERE ativo = 1
            ORDER BY nome, tamanho, cor
        """).fetchall()


def registrar_movimentacao(produto_id, tipo, quantidade, observacao=""):
    if tipo not in ("ENTRADA", "SAIDA"):
        raise ValueError("Tipo de movimentação inválido.")

    if quantidade <= 0:
        raise ValueError("A quantidade deve ser maior que zero.")

    with conectar() as conexao:
        produto = conexao.execute("""
            SELECT quantidade, ativo FROM produtos WHERE id = ?
        """, (produto_id,)).fetchone()

        if produto is None:
            raise ValueError("Produto não encontrado.")

        if produto["ativo"] == 0:
            raise ValueError("Não é possível movimentar um produto desativado.")

        estoque_atual = produto["quantidade"]

        if tipo == "SAIDA":
            if quantidade > estoque_atual:
                raise ValueError("Estoque insuficiente.")
            nova_quantidade = estoque_atual - quantidade
        else:
            nova_quantidade = estoque_atual + quantidade

        conexao.execute("""
            UPDATE produtos
            SET quantidade = ?
            WHERE id = ?
        """, (nova_quantidade, produto_id))

        conexao.execute("""
            INSERT INTO movimentacoes
            (produto_id, tipo, quantidade, observacao)
            VALUES (?, ?, ?, ?)
        """, (produto_id, tipo, quantidade, observacao))


def listar_movimentacoes():
    with conectar() as conexao:
        return conexao.execute("""
            SELECT
                m.id,
                p.nome,
                p.referencia,
                p.segmento,
                p.tipo_peca,
                p.tamanho,
                p.cor,
                m.tipo,
                m.quantidade,
                m.observacao,
                m.data_movimentacao
            FROM movimentacoes m
            JOIN produtos p ON p.id = m.produto_id
            ORDER BY m.id DESC
        """).fetchall()


def obter_resumo():
    with conectar() as conexao:
        return conexao.execute("""
            SELECT
                COUNT(*) AS total_produtos,
                COALESCE(SUM(quantidade), 0) AS total_unidades,
                COALESCE(
                    SUM(
                        CASE
                            WHEN quantidade <= estoque_minimo THEN 1
                            ELSE 0
                        END
                    ), 0
                ) AS estoque_baixo
            FROM produtos
            WHERE ativo = 1
        """).fetchone()

def listar_estoque_baixo():
    with conectar() as conexao:
        return conexao.execute("""
            SELECT * FROM produtos
            WHERE ativo = 1
            AND quantidade <= estoque_minimo
            ORDER BY quantidade ASC
        """).fetchall()

def desativar_produto(produto_id):
    with conectar() as conexao:
        conexao.execute("""
            UPDATE produtos
            SET ativo = 0
            WHERE id = ?
        """, (produto_id,))


def reativar_produto(produto_id):
    with conectar() as conexao:
        conexao.execute("""
            UPDATE produtos
            SET ativo = 1
            WHERE id = ?
        """, (produto_id,))


def listar_produtos_inativos():
    with conectar() as conexao:
        return conexao.execute("""
            SELECT * FROM produtos
            WHERE ativo = 0
            ORDER BY nome, tamanho, cor
        """).fetchall()