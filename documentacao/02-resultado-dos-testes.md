## Resultados dos testes funcionais

### 1. Cadastro de produtos
**Status:** Aprovado

Foram cadastradas três variações do produto Camiseta Básica, utilizando a mesma referência TEST001 e diferentes combinações de cor e tamanho.

### 2. Saída de estoque
**Status:** Aprovado

Foi registrada uma saída de 2 unidades da variação Preto / M.

- Estoque anterior: 10 unidades.
- Quantidade retirada: 2 unidades.
- Estoque posterior: 8 unidades.
- A movimentação foi registrada no histórico.

### 3. Entrada de estoque
**Status:** Aprovado

Foi registrada uma entrada de 4 unidades da variação Preto / M.

- Estoque anterior: 8 unidades.
- Quantidade adicionada: 4 unidades.
- Estoque posterior: 12 unidades.
- A movimentação foi registrada no histórico.

### 4. Alerta de estoque baixo
**Status:** Aprovado

Foi registrada uma saída de 2 unidades da variação Preto / P.

- Estoque anterior: 5 unidades.
- Quantidade retirada: 2 unidades.
- Estoque posterior: 3 unidades.
- A variação foi identificada pelo sistema como estoque baixo.

### 5. Desativação de produto
**Status:** Aprovado

Foi desativada a variação Branco / G.

Foi verificado que:
- A variação deixou de aparecer entre os produtos ativos.
- Os indicadores do painel foram atualizados.
- A variação deixou de aparecer na consulta de estoque.

### 6. Reativação de produto
**Status:** Aprovado

A variação anteriormente desativada foi reativada.

Foi verificado que:
- O produto voltou a aparecer entre os produtos ativos.
- Os indicadores do painel foram atualizados.
- A variação voltou a aparecer na consulta de estoque.
- Os dados e a quantidade em estoque foram preservados.

### 7. Validação de saída maior que o estoque
**Status:** Aprovado

Foi realizada uma tentativa de saída de 10 unidades da variação Preto / P, que possuía apenas 3 unidades disponíveis.

Foi verificado que:

- O estoque disponível era de 3 unidades.
- Quantidade de Saída solicitada: 10 unidades.
- O sistema apresentou aviso de "Estoque insuficiente".
- O estoque permaneceu em 3 unidades.
- Nenhuma movimentação de saída foi registrada

## Observações

Os testes foram realizados utilizando dados de demonstração, com a finalidade de verificar as funcionalidades existentes do sistema.

As evidências visuais correspondentes estão armazenadas na pasta `documentacao/03-evidencias/`.