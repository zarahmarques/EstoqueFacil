# Plano de testes funcionais

## 1. Objetivo

Verificar o funcionamento das principais funcionalidades do Estoque Fácil, identificando possíveis erros e confirmando se as operações de gerenciamento de estoque ocorrem conforme o esperado.

## 2. Ambiente de testes

- Linguagem: Python
- Interface: Streamlit
- Banco de dados: SQLite
- Ambiente: execução local em Windows
- Dados: produtos fictícios cadastrados para testes.

## 3. Funcionalidades testadas

| ID | Funcionalidade | Verificação esperada |
|---|---|---|
| T01 | Cadastro de produtos | Permitir cadastrar produtos e suas variações de cor e tamanho. |
| T02 | Saída de estoque | Reduzir corretamente a quantidade disponível e registrar a movimentação. |
| T03 | Entrada de estoque | Aumentar corretamente a quantidade disponível e registrar a movimentação. |
| T04 | Alerta de estoque baixo | Identificar variações cuja quantidade seja igual ou inferior ao estoque mínimo. |
| T05 | Desativação de produto | Retirar a variação das consultas de produtos ativos sem apagar seus dados. |
| T06 | Reativação de produto | Restaurar a variação e preservar suas informações e quantidade. |
| T07 | Validação de saída | Impedir retiradas superiores à quantidade disponível. |

## 4. Critérios de aprovação

Um teste será considerado aprovado quando o sistema apresentar o comportamento esperado, atualizar corretamente os dados e preservar a integridade das informações armazenadas.

## 5. Registro das evidências

Os resultados e as evidências visuais dos testes estão documentados em:

- `02-resultado-dos-testes.md`
- `03-evidencias/`

