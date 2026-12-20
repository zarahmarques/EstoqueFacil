
import streamlit as st
import pandas as pd

from database import (
    inicializar_banco,
    cadastrar_produto,
    listar_produtos,
    registrar_movimentacao,
    listar_movimentacoes,
    obter_resumo,
    listar_estoque_baixo,
    desativar_produto,
    reativar_produto,
    listar_produtos_inativos
)

# Configuração da página
st.set_page_config(
    page_title="Estoque Fácil",
    page_icon="📦",
    layout="wide"
)

# Inicializa o banco de dados
inicializar_banco()

def exibir_registros(registros, campos):
    for registro in registros:
        with st.container(border=True):

            # Nome do produto em destaque
            if "nome" in registro.keys():
                st.subheader(registro["nome"])

            # Informações em duas colunas
            coluna_esquerda, coluna_direita = st.columns(2)

            for indice, (rotulo, campo) in enumerate(campos):

                # Evita repetir o nome no cartão
                if campo == "nome":
                    continue

                valor = registro[campo]

                if valor is None or valor == "":
                    valor = "Não informado"

                coluna = (
                    coluna_esquerda
                    if indice % 2 == 0
                    else coluna_direita
                )

                if campo == "quantidade" and "estoque_minimo" in registro.keys():
                    estoque_minimo = registro["estoque_minimo"]

                    cor = (
                        "#dc3545"
                        if valor <= estoque_minimo
                        else "#16a34a"
                    )

                    coluna.markdown(
                        f"""
                        <div>
                            <p style="font-weight: bold; margin-bottom: 0;">
                                {rotulo}
                            </p>
                            <p style="font-size: 38px; font-weight: bold;
                                    color: {cor}; margin-top: 0;">
                                {valor}
                            </p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                else:
                    coluna.markdown(f"**{rotulo}:** {valor}")
                
st.title("📦 Estoque Fácil")
st.caption("Controle simples e gratuito de estoque para pequenos negócios.")

# Menu lateral
pagina = st.sidebar.radio(
    "Menu principal",
    [
        "Painel inicial",
        "Cadastrar produto",
        "Consultar estoque",
        "Registrar movimentação",
        "Histórico de movimentações",
        "Gerenciar produtos"
    ]
)

# PAINEL INICIAL
if pagina == "Painel inicial":
    st.header("Visão geral do estoque")

    resumo = obter_resumo()

    col1, col2, col3 = st.columns(3)

    col1.metric("Produtos cadastrados", resumo["total_produtos"])
    col2.metric("Unidades em estoque", resumo["total_unidades"])
    col3.metric("Estoque baixo", resumo["estoque_baixo"])

    st.subheader("Produtos que precisam de atenção")

    produtos_baixos = listar_estoque_baixo()

    if produtos_baixos:
        exibir_registros(
            produtos_baixos,
            [
                ("Produto", "nome"),
                ("Referência", "referencia"),
                ("Segmento", "segmento"),
                ("Tipo de peça", "tipo_peca"),
                ("Tamanho", "tamanho"),
                ("Cor", "cor"),
                ("Quantidade", "quantidade"),
                ("Estoque mínimo", "estoque_minimo")
            ]
        )
    else:
        st.success("Nenhum produto com estoque baixo.")

# CADASTRAR PRODUTO
elif pagina == "Cadastrar produto":
    st.header("Cadastrar novo produto")

    with st.form("form_produto"):
        nome = st.text_input("Nome do produto")
        referencia = st.text_input("Referência")

        genero = st.selectbox(
            "Público",
            ["Feminino", "Masculino", "Unissex"]
        )

        faixa_etaria = st.selectbox(
            "Faixa etária",
            ["Adulto", "Infantil"]
        )

        segmento_opcoes = [
            "Fitness",
            "Casual",
            "Moda íntima",
            "Praia",
            "Social",
            "Outros"
        ]

        segmento_selecionado = st.selectbox(
            "Segmento",
            segmento_opcoes
        )

        segmento_personalizado = st.text_input(
            "Se selecionou 'Outros', informe o segmento"
        )

        tipo_opcoes = [
            "Blusa",
            "Top",
            "Camiseta",
            "Camisa",
            "Short",
            "Calça",
            "Vestido",
            "Saia",
            "Cueca",
            "Calcinha",
            "Outros"
        ]

        tipo_selecionado = st.selectbox(
            "Tipo de peça",
            tipo_opcoes
        )

        tipo_personalizado = st.text_input(
            "Se selecionou 'Outros', informe o tipo de peça"
        )

        modelo = st.text_input(
            "Modelo",
            placeholder="Ex.: Polo, Regata, Nadador, Básica"
        )

        tamanho = st.text_input(
            "Tamanho",
            placeholder="Ex.: P, M, G, GG"
        )

        cor = st.text_input("Cor")

        col1, col2 = st.columns(2)

        quantidade = col1.number_input(
            "Quantidade inicial",
            min_value=0,
            step=1
        )

        estoque_minimo = col2.number_input(
            "Estoque mínimo",
            min_value=0,
            value=5,
            step=1
        )

        enviar = st.form_submit_button("Cadastrar produto")

        if enviar:
            segmento = (
                segmento_personalizado.strip()
                if segmento_selecionado == "Outros"
                else segmento_selecionado
            )

            tipo_peca = (
                tipo_personalizado.strip()
                if tipo_selecionado == "Outros"
                else tipo_selecionado
            )

            if not nome.strip() or not modelo.strip():
                st.error("Preencha pelo menos o nome e o modelo do produto.")

            elif not segmento:
                st.error("Informe o segmento do produto.")

            elif not tipo_peca:
                st.error("Informe o tipo de peça.")

            else:
                try:
                    cadastrar_produto(
                        nome.strip(),
                        referencia.strip(),
                        genero,
                        faixa_etaria,
                        segmento,
                        tipo_peca,
                        modelo.strip(),
                        tamanho.strip(),
                        cor.strip(),
                        int(quantidade),
                        int(estoque_minimo)
                    )

                    st.success("Produto cadastrado com sucesso!")

                except Exception as erro:
                    st.error(f"Não foi possível cadastrar: {erro}")


# CONSULTAR ESTOQUE
elif pagina == "Consultar estoque":
    st.header("Estoque de produtos")
    st.caption(
        "Consulte os produtos de forma consolidada e abra cada item "
        "para visualizar suas variações de tamanho e cor."
    )

    produtos = listar_produtos()

    if produtos:
        df = pd.DataFrame([dict(p) for p in produtos])

        termo = st.text_input("Pesquisar por nome ou referência")

        colunas_pesquisa = ["nome", "referencia", "segmento", "tipo_peca", "modelo"]
        if termo:
            mascara = df[colunas_pesquisa].fillna("").astype(str).apply(
                lambda coluna: coluna.str.contains(
                    termo, case=False, regex=False
                )
            ).any(axis=1)
            df = df[mascara]

        if df.empty:
            st.info("Nenhum produto encontrado para essa pesquisa.")
        else:
            # A referência identifica o produto. Quando não houver referência,
            # usa-se uma combinação de características para evitar agrupar
            # todos os produtos sem referência em um único registro.
            def chave_do_grupo(linha):
                referencia = str(linha["referencia"] or "").strip()
                if referencia:
                    return ("referencia", referencia.casefold())

                return (
                    "sem_referencia",
                    str(linha["nome"] or "").strip().casefold(),
                    str(linha["genero"] or "").strip().casefold(),
                    str(linha["faixa_etaria"] or "").strip().casefold(),
                    str(linha["segmento"] or "").strip().casefold(),
                    str(linha["tipo_peca"] or "").strip().casefold(),
                    str(linha["modelo"] or "").strip().casefold(),
                )

            df = df.copy()
            df["_grupo"] = df.apply(chave_do_grupo, axis=1)
            grupos = list(df.groupby("_grupo", sort=False, dropna=False))

            resumo_produtos = []
            for _, variacoes in grupos:
                produto = variacoes.iloc[0]
                resumo_produtos.append({
                    "Produto": produto["nome"],
                    "Referência": produto["referencia"] or "Não informada",
                    "Segmento": produto["segmento"],
                    "Tipo de peça": produto["tipo_peca"],
                    "Modelo": produto["modelo"],
                    "Unidades em estoque": int(variacoes["quantidade"].sum()),
                    "Variações": len(variacoes),
                })

            st.dataframe(
                pd.DataFrame(resumo_produtos),
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Detalhes dos produtos")
            for indice, (_, variacoes) in enumerate(grupos):
                produto = variacoes.iloc[0]
                nome = produto["nome"]
                referencia = produto["referencia"] or "Sem referência"
                total_unidades = int(variacoes["quantidade"].sum())

                with st.expander(
                    f"{nome} | {referencia} | {total_unidades} unidade(s)"
                ):
                    st.markdown(
                        f"**Segmento:** {produto['segmento']}  \n"
                        f"**Tipo de peça:** {produto['tipo_peca']}  \n"
                        f"**Modelo:** {produto['modelo']}"
                    )

                    detalhes = variacoes[[
                        "tamanho", "cor", "quantidade", "estoque_minimo"
                    ]].copy()
                    detalhes = detalhes.rename(columns={
                        "tamanho": "Tamanho",
                        "cor": "Cor",
                        "quantidade": "Quantidade",
                        "estoque_minimo": "Estoque mínimo",
                    })
                    detalhes["Tamanho"] = detalhes["Tamanho"].fillna("Não informado")
                    detalhes["Cor"] = detalhes["Cor"].fillna("Não informada")
                    detalhes["Situação"] = detalhes.apply(
                        lambda linha: "Estoque baixo"
                        if linha["Quantidade"] <= linha["Estoque mínimo"]
                        else "Normal",
                        axis=1
                    )

                    st.dataframe(
                        detalhes,
                        use_container_width=True,
                        hide_index=True
                    )
    else:
        st.info("Ainda não existem produtos cadastrados.")

# REGISTRAR MOVIMENTAÇÃO
elif pagina == "Registrar movimentação":
    st.header("Registrar entrada ou saída")

    produtos = listar_produtos()

    if produtos:
        opcoes = {
            (
                f'{p["nome"]} | {p["segmento"]} | '
                f'{p["tipo_peca"]} | '
                f'{p["tamanho"] or "Sem tamanho"} | '
                f'{p["cor"] or "Sem cor"} | '
                f'Estoque: {p["quantidade"]}'
            ): p["id"]
            for p in produtos
        }

        with st.form("form_movimentacao"):
            produto_escolhido = st.selectbox(
                "Selecione o produto",
                list(opcoes.keys())
            )

            tipo = st.selectbox(
                "Tipo de movimentação",
                ["ENTRADA", "SAIDA"],
                format_func=lambda x: (
                    "Entrada" if x == "ENTRADA" else "Saída"
                )
            )

            quantidade = st.number_input(
                "Quantidade",
                min_value=1,
                step=1
            )

            observacao = st.text_input(
                "Observação",
                placeholder="Ex.: Compra de mercadoria ou venda presencial"
            )

            enviar = st.form_submit_button(
                "Registrar movimentação"
            )

            if enviar:
                try:
                    registrar_movimentacao(
                        opcoes[produto_escolhido],
                        tipo,
                        int(quantidade),
                        observacao.strip()
                    )

                    st.success("Movimentação registrada com sucesso!")

                except ValueError as erro:
                    st.error(str(erro))

    else:
        st.info("Cadastre um produto antes de registrar movimentações.")

# HISTÓRICO
elif pagina == "Histórico de movimentações":
    st.header("Histórico de movimentações")

    movimentacoes = listar_movimentacoes()

    if movimentacoes:
        exibir_registros(
            movimentacoes,
            [
                ("Produto", "nome"),
                ("Referência", "referencia"),
                ("Segmento", "segmento"),
                ("Tipo de peça", "tipo_peca"),
                ("Tamanho", "tamanho"),
                ("Cor", "cor"),
                ("Movimentação", "tipo"),
                ("Quantidade", "quantidade"),
                ("Observação", "observacao"),
                ("Data", "data_movimentacao")
            ]
        )
    else:
        st.info("Ainda não existem movimentações registradas.")

elif pagina == "Gerenciar produtos":
    st.header("Gerenciar produtos")

    st.subheader("Produtos ativos")

    produtos_ativos = listar_produtos()

    if produtos_ativos:
        for produto in produtos_ativos:
            with st.container(border=True):
                st.subheader(produto["nome"])

                st.write(f"Referência: {produto['referencia']}")
                st.write(f"Tamanho: {produto['tamanho']}")
                st.write(f"Cor: {produto['cor']}")
                st.write(f"Quantidade em estoque: {produto['quantidade']}")

                if st.button(
                    "Desativar produto",
                    key=f"desativar_{produto['id']}"
                ):
                    desativar_produto(produto["id"])
                    st.success("Produto desativado!")
                    st.rerun()
    else:
        st.info("Não existem produtos ativos.")

    st.divider()

    st.subheader("Produtos inativos")

    produtos_inativos = listar_produtos_inativos()

    if produtos_inativos:
        for produto in produtos_inativos:
            with st.container(border=True):
                st.subheader(produto["nome"])

                st.write(f"Referência: {produto['referencia']}")
                st.write(f"Tamanho: {produto['tamanho']}")
                st.write(f"Cor: {produto['cor']}")
                st.write(f"Quantidade em estoque: {produto['quantidade']}")

                if st.button(
                    "Reativar produto",
                    key=f"reativar_{produto['id']}"
                ):
                    reativar_produto(produto["id"])
                    st.success("Produto reativado!")
                    st.rerun()
    else:
        st.info("Não existem produtos inativos.")