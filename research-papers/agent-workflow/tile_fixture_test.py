# SPDX-License-Identifier: Apache-2.0

"""Check the ordered stabilizer supports of an 18-qubit Tile code."""

import galois
import numpy as np

# Hand-translated supports for D=1, L=M=3, f=1+x+xy, and g=1+y+xy.  The tile displacements
# come from Proposition 1.6 of Leon Schropp's Fold-transversal Gates for Tile Codes.
# Following math-spec.md, the source labels X-checks and the target labels Z-checks.
# Rows are lexicographic in (i, j).  Columns are 3*i+j for horizontal qubits and 9+3*i+j
# for vertical qubits, as in Notation 1.8.  Qubits outside either 3-by-3 grid are omitted.
_Z_SUPPORTS = (
    (0, 9, 10),  # (0, 0)
    (1, 10, 11),  # (0, 1)
    (0, 1, 3, 10, 12, 13),  # (1, 0)
    (1, 2, 4, 11, 13, 14),  # (1, 1)
    (3, 4, 6, 13, 15, 16),  # (2, 0)
    (4, 5, 7, 14, 16, 17),  # (2, 1)
    (6, 7, 16),  # (3, 0)
    (7, 8, 17),  # (3, 1)
)
_X_SUPPORTS = (
    (0, 9, 12),  # (0, 0)
    (0, 1, 3, 10, 12, 13),  # (0, 1)
    (1, 2, 4, 11, 13, 14),  # (0, 2)
    (2, 5, 14),  # (0, 3)
    (3, 12, 15),  # (1, 0)
    (3, 4, 6, 13, 15, 16),  # (1, 1)
    (4, 5, 7, 14, 16, 17),  # (1, 2)
    (5, 8, 17),  # (1, 3)
)


def test_tile_fixture() -> None:
    """Check every support and the CSS parameters over the binary field."""
    matrix_x, matrix_z = _evaluate_checks()

    # Compare each evaluated row with its hand-translated support.
    assert matrix_x.shape == matrix_z.shape == (8, 18)
    for check_type, matrix, supports in (
        ("X", matrix_x, _X_SUPPORTS),
        ("Z", matrix_z, _Z_SUPPORTS),
    ):
        for row_index, (row, support) in enumerate(zip(matrix, supports, strict=True)):
            np.testing.assert_array_equal(
                np.flatnonzero(row), support, err_msg=f"{check_type}-check row {row_index}"
            )

    # GF2 arrays dispatch multiplication and rank to exact finite-field arithmetic.
    assert not np.any(matrix_z @ matrix_x.T)
    rank_x = np.linalg.matrix_rank(matrix_x)
    rank_z = np.linalg.matrix_rank(matrix_z)
    assert rank_x == rank_z == 8
    assert matrix_x.shape[1] - rank_x - rank_z == 2


def _evaluate_checks() -> tuple[galois.FieldArray, galois.FieldArray]:
    # Use exponent pairs for x^i y^(-j) in each term of the finite complex.
    f = ((0, 0), (1, 0), (1, 1))
    g = ((0, 0), (0, 1), (1, 1))
    basis_x = [(i, -j) for i in range(2) for j in range(4)]
    basis_qubits = [(i, -j) for i in range(3) for j in range(3)]
    basis_z = [(i, -j) for i in range(4) for j in range(2)]

    # Read target coefficients of (g*u, f*u).  Each source image is a row of H_X.
    rows_x = []
    for source in basis_x:
        horizontal = _multiply_monomial(source, g)
        vertical = _multiply_monomial(source, f)
        rows_x.append(
            [target in horizontal for target in basis_qubits]
            + [target in vertical for target in basis_qubits]
        )

    # Read target coefficients of f*h+g*v.  Each source image is a column of H_Z.
    columns_z = []
    for polynomial in (f, g):
        for source in basis_qubits:
            product = _multiply_monomial(source, polynomial)
            columns_z.append([target in product for target in basis_z])

    return galois.GF2(rows_x), galois.GF2(columns_z).T


def _multiply_monomial(
    monomial: tuple[int, int], polynomial: tuple[tuple[int, int], ...]
) -> set[tuple[int, int]]:
    # Multiplication adds exponents and preserves the distinct terms of the polynomial.
    x_degree, y_degree = monomial
    return {(x_degree + a, y_degree + b) for a, b in polynomial}
