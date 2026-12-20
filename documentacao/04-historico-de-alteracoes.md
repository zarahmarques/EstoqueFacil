# Histórico de alterações — Estoque Fácil

## Versão 1.0 — Versão funcional para testes

### Desenvolvimento inicial
- Criação da aplicação utilizando Python e Streamlit.
- Configuração do banco de dados SQLite.
- Criação das tabelas de produtos e movimentações.

### Gerenciamento de produtos
- Implementação do cadastro de produtos.
- Organização dos produtos por referência, gênero, faixa etária, segmento, tipo de peça e modelo.
- Cadastro de variações por cor e tamanho.
- Implementação da desativação e reativação de produtos.

### Controle de estoque
- Implementação do registro de entradas e saídas.
- Atualização automática das quantidades em estoque.
- Validação para impedir saídas superiores ao estoque disponível.
- Registro do histórico de movimentações.
- Identificação de produtos com estoque baixo.

### Interface e consulta
- Desenvolvimento do painel inicial com indicadores de estoque.
- Implementação da consulta de produtos.
- Organização da visualização por produto, permitindo consultar suas variações.

### Testes e documentação
- Realização de testes funcionais com dados de demonstração.
- Registro dos resultados e evidências.
- Criação da documentação técnica do projeto.

## Melhorias futuras
- Preenchimento automático de informações ao inserir uma referência já cadastrada.
- Implementação de autenticação e diferentes níveis de acesso.
- Disponibilização da aplicação para acesso remoto.
- Implementação de backups e estratégias de recuperação de dados.
- Expansão dos recursos de análise de estoque e apoio à reposição.
