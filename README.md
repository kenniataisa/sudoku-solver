## Objetivo

Desenvolver um programa capaz de resolver automaticamente um tabuleiro de Sudoku 9x9, respeitando os números já preenchidos e todas as regras do jogo.

## Demonstração Interativa

Acesse a interface web do projeto hospedada na Vercel para visualizar o mapeamento de variáveis SAT e testar a resolução do tabuleiro diretamente no navegador:

**[Acessar Sudoku SAT Solver Online](https://sudoku-solver-frontend-1htd-gold.vercel.app)**

## Tecnologias utilizadas

- **Python 3:** linguagem utilizada na implementação.
- **PySAT:** biblioteca utilizada para trabalhar com problemas SAT.
- **Glucose4:** solucionador SAT utilizado para verificar a satisfatibilidade das restrições.

## Como funciona

O programa transforma as possibilidades de preenchimento do Sudoku em variáveis proposicionais e organiza as regras do jogo em cláusulas lógicas.

Cada variável representa a possibilidade de determinado número ocupar uma posição específica do tabuleiro.

Para isso, são utilizadas cinco informações:

- Número que pode ocupar a posição;
- Posição interna da célula no quadrante;
- Posição do quadrante no tabuleiro.

Os mapeamentos convertem as proposições em números inteiros, permitindo que sejam utilizadas pelo solucionador SAT. 

### Restrições implementadas

O programa utiliza as seguintes restrições:

1. **Pelo menos um número por célula:** garante que cada posição receba um valor entre 1 e 9.
2. **No máximo um número por célula:** impede que uma mesma posição receba dois valores diferentes.
3. **Linhas:** impede a repetição de um número na mesma linha.
4. **Colunas:** impede a repetição de um número na mesma coluna.
5. **Quadrantes:** impede a repetição de um número dentro de cada quadrante de 3x3.

Além disso, os números que já estão preenchidos no tabuleiro são adicionados como condições obrigatórias, garantindo que sejam preservados durante a resolução.

### Execução do solucionador

Após a construção das restrições, todas as cláusulas são enviadas ao Glucose4.

O solucionador verifica se existe uma combinação que satisfaça todas as condições. Caso encontre uma solução, o programa recupera o modelo e utiliza os mapeamentos para reconstruir o tabuleiro.

Se não houver uma combinação válida, o programa informa que o Sudoku não possui solução.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/kenniataisa/sudoku-solver.git
```

### 2. Instalar a dependência

```bash
pip install python-sat
```

### 3. Executar o programa

```bash
python solucionador.py
```

## Entrada e saída

O tabuleiro inicial é definido na variável `TABULEIRO_INICIAL`.

Os números de 1 a 9 representam as posições já preenchidas, enquanto o número 0 representa uma posição vazia.

Ao executar o programa, o resultado é apresentado no terminal.

**Exemplo de saída:**

```text
Sudoku resolvido:

[5, 3, 4, 6, 7, 8, 9, 1, 2]
[6, 7, 2, 1, 9, 5, 3, 4, 8]
[1, 9, 8, 3, 4, 2, 5, 6, 7]
[8, 5, 9, 7, 6, 1, 4, 2, 3]
[4, 2, 6, 8, 5, 3, 7, 9, 1]
[7, 1, 3, 9, 2, 4, 8, 5, 6]
[9, 6, 1, 5, 3, 7, 2, 8, 4]
[2, 8, 7, 4, 1, 9, 6, 3, 5]
[3, 4, 5, 2, 8, 6, 1, 7, 9]
```

## Estrutura do projeto

```text
sudoku-solver/
│
├── solucionador.py
└── README.md
```

## Considerações finais

O projeto demonstra a aplicação da lógica proposicional na resolução de um problema de restrições. Por meio da transformação das regras do Sudoku em cláusulas SAT, é possível utilizar um solucionador lógico para encontrar automaticamente uma solução válida para o tabuleiro.
