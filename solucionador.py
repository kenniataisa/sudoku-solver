from pysat.solvers import Glucose4  # pyright: ignore[reportMissingImports]

TABULEIRO_INICIAL = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]


def resolver_sudoku(tabuleiro):

    if len(tabuleiro) != 9 or any(len(linha) != 9 for linha in tabuleiro):
        raise ValueError("O tabuleiro deve possuir 9 linhas e 9 colunas.")

    for linha in tabuleiro:
        for value in linha:
            if not isinstance(value, int) or value not in range(10):
                raise ValueError("Os valores devem ser números inteiros entre 0 e 9.")

    mapping_to_int = {}
    mapping_from_int = {}
    counter_mapping = 1

    for quadrante_i in [1, 2, 3]:
        for quadrante_j in [1, 2, 3]:
            for matrix_i in [1, 2, 3]:
                for matrix_j in [1, 2, 3]:
                    for value in range(1, 10):

                        proposition = (
                            f"{value}_{matrix_i}_{matrix_j}_"
                            f"{quadrante_i}_{quadrante_j}"
                        )

                        mapping_to_int[proposition] = counter_mapping
                        mapping_from_int[counter_mapping] = proposition

                        counter_mapping += 1

    formula = []

    for quadrante_i in [1, 2, 3]:
        for quadrante_j in [1, 2, 3]:
            for matrix_i in [1, 2, 3]:
                for matrix_j in [1, 2, 3]:

                    clause = []

                    for value in range(1, 10):

                        proposition = (
                            f"{value}_{matrix_i}_{matrix_j}_"
                            f"{quadrante_i}_{quadrante_j}"
                        )

                        clause.append(mapping_to_int[proposition])

                    formula.append(clause)

    for quadrante_i in [1, 2, 3]:
        for quadrante_j in [1, 2, 3]:
            for matrix_i in [1, 2, 3]:
                for matrix_j in [1, 2, 3]:

                    for value in range(1, 10):
                        for different_value in range(value + 1, 10):

                            proposition_1 = (
                                f"{value}_{matrix_i}_{matrix_j}_"
                                f"{quadrante_i}_{quadrante_j}"
                            )

                            proposition_2 = (
                                f"{different_value}_{matrix_i}_{matrix_j}_"
                                f"{quadrante_i}_{quadrante_j}"
                            )

                            literal_1 = mapping_to_int[proposition_1]
                            literal_2 = mapping_to_int[proposition_2]

                            formula.append([-literal_1, -literal_2])

    for linha in range(9):
        for value in range(1, 10):

            for coluna_1 in range(9):
                for coluna_2 in range(coluna_1 + 1, 9):

                    quadrante_i_1 = linha // 3 + 1
                    quadrante_j_1 = coluna_1 // 3 + 1
                    matrix_i_1 = linha % 3 + 1
                    matrix_j_1 = coluna_1 % 3 + 1

                    quadrante_i_2 = linha // 3 + 1
                    quadrante_j_2 = coluna_2 // 3 + 1
                    matrix_i_2 = linha % 3 + 1
                    matrix_j_2 = coluna_2 % 3 + 1

                    proposition_1 = (
                        f"{value}_{matrix_i_1}_{matrix_j_1}_"
                        f"{quadrante_i_1}_{quadrante_j_1}"
                    )

                    proposition_2 = (
                        f"{value}_{matrix_i_2}_{matrix_j_2}_"
                        f"{quadrante_i_2}_{quadrante_j_2}"
                    )

                    formula.append([
                        -mapping_to_int[proposition_1],
                        -mapping_to_int[proposition_2]
                    ])

    for coluna in range(9):
        for value in range(1, 10):

            for linha_1 in range(9):
                for linha_2 in range(linha_1 + 1, 9):

                    quadrante_i_1 = linha_1 // 3 + 1
                    quadrante_j_1 = coluna // 3 + 1
                    matrix_i_1 = linha_1 % 3 + 1
                    matrix_j_1 = coluna % 3 + 1

                    quadrante_i_2 = linha_2 // 3 + 1
                    quadrante_j_2 = coluna // 3 + 1
                    matrix_i_2 = linha_2 % 3 + 1
                    matrix_j_2 = coluna % 3 + 1

                    proposition_1 = (
                        f"{value}_{matrix_i_1}_{matrix_j_1}_"
                        f"{quadrante_i_1}_{quadrante_j_1}"
                    )

                    proposition_2 = (
                        f"{value}_{matrix_i_2}_{matrix_j_2}_"
                        f"{quadrante_i_2}_{quadrante_j_2}"
                    )

                    formula.append([
                        -mapping_to_int[proposition_1],
                        -mapping_to_int[proposition_2]
                    ])

    for quadrante_i in [1, 2, 3]:
        for quadrante_j in [1, 2, 3]:
            for value in range(1, 10):

                celulas_quadrante = []

                for matrix_i in [1, 2, 3]:
                    for matrix_j in [1, 2, 3]:
                        celulas_quadrante.append((matrix_i, matrix_j))

                for indice_1 in range(9):
                    for indice_2 in range(indice_1 + 1, 9):

                        matrix_i_1, matrix_j_1 = celulas_quadrante[indice_1]
                        matrix_i_2, matrix_j_2 = celulas_quadrante[indice_2]

                        proposition_1 = (
                            f"{value}_{matrix_i_1}_{matrix_j_1}_"
                            f"{quadrante_i}_{quadrante_j}"
                        )

                        proposition_2 = (
                            f"{value}_{matrix_i_2}_{matrix_j_2}_"
                            f"{quadrante_i}_{quadrante_j}"
                        )

                        formula.append([
                            -mapping_to_int[proposition_1],
                            -mapping_to_int[proposition_2]
                        ])

    for linha in range(9):
        for coluna in range(9):

            value = tabuleiro[linha][coluna]

            if value != 0:

                quadrante_i = linha // 3 + 1
                quadrante_j = coluna // 3 + 1

                matrix_i = linha % 3 + 1
                matrix_j = coluna % 3 + 1

                proposition = (
                    f"{value}_{matrix_i}_{matrix_j}_"
                    f"{quadrante_i}_{quadrante_j}"
                )

                formula.append([mapping_to_int[proposition]])

    solucionador = Glucose4()

    try:
        for clause in formula:
            solucionador.add_clause(clause)

        if not solucionador.solve():
            return None

        modelo = solucionador.get_model()

        tabuleiro_resolvido = [
            [0 for _ in range(9)] for _ in range(9)
        ]

        for literal in modelo:

            if literal > 0:

                proposition = mapping_from_int[literal]

                value, matrix_i, matrix_j, quadrante_i, quadrante_j = (
                    map(int, proposition.split("_"))
                )

                linha = (quadrante_i - 1) * 3 + (matrix_i - 1)
                coluna = (quadrante_j - 1) * 3 + (matrix_j - 1)

                tabuleiro_resolvido[linha][coluna] = value

        return tabuleiro_resolvido

    finally:
        solucionador.delete()


solucao = resolver_sudoku(TABULEIRO_INICIAL)

if solucao is None:
    print("Não existe solução para este Sudoku.")

else:
    print("Sudoku resolvido:\n")

    for linha in solucao:
        print(linha)
