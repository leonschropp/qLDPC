# SPDX-License-Identifier: Apache-2.0

"""Build the finite rectangular complex from Schropp's Fold-transversal Gates for Tile Codes."""

import itertools
import operator
from collections.abc import Iterable
from typing import Literal, NamedTuple, SupportsIndex

import galois
import numpy as np

_Site = tuple[int, int]
_Qubit = tuple[Literal["h", "v"], int, int]
_Support = Iterable[tuple[SupportsIndex, SupportsIndex]]


class TileMatrices(NamedTuple):
    """Binary check matrices and their X-row, Z-row, and shared column labels."""

    matrix_x: galois.FieldArray
    matrix_z: galois.FieldArray
    x_checks: tuple[_Site, ...]
    z_checks: tuple[_Site, ...]
    qubits: tuple[_Qubit, ...]


def build_tile_matrices(
    degree: SupportsIndex,
    length_x: SupportsIndex,
    length_y: SupportsIndex,
    f: _Support,
    g: _Support,
) -> TileMatrices:
    """Construct the ordered X and Z checks of an open rectangular patch over GF(2).

    Following the 18-qubit fixture, X checks label degree -2 and Z checks label degree 0.
    The manuscript's CSS convention assigns Z checks to degree -2 and X checks to degree 0.

    All labels are zero-based.  Check labels are lexicographic in (i, j), the indices of
    x**i * y**(-j).  Qubit labels are (orientation, i, j), with the horizontal block before
    the vertical block and the same ordering within each block.  Check rows can be dependent.

    Args:
        degree: Common positive degree in each variable of both polynomials.
        length_x: Patch size along x, strictly greater than degree + 1.
        length_y: Patch size along y, strictly greater than degree + 1.
        f: Distinct nonnegative integer exponent pairs (a, b) for the terms x**a * y**b
            of coefficient one.  The maximum exponent in each variable must equal degree.
        g: The second polynomial's support, subject to the same constraints as f.
    """
    # Validate the patch and polynomial supports before allocating the matrices.
    degree, length_x, length_y = map(_integer, (degree, length_x, length_y))
    if degree <= 0:
        raise ValueError("Tile degree must be positive.")
    if min(length_x, length_y) <= degree + 1:
        raise ValueError("Both patch sizes must exceed degree + 1.")
    support_f = _validate_support(f, degree, "f")
    support_g = _validate_support(g, degree, "g")

    # Index the three terms of the complex in lexicographic order.
    x_checks = tuple(itertools.product(range(length_x - degree), range(length_y + degree)))
    sites = tuple(itertools.product(range(length_x), range(length_y)))
    z_checks = tuple(itertools.product(range(length_x + degree), range(length_y - degree)))
    qubits: tuple[_Qubit, ...] = tuple(("h", i, j) for i, j in sites) + tuple(
        ("v", i, j) for i, j in sites
    )
    num_sites = len(sites)
    matrix_x = galois.GF2.Zeros((len(x_checks), 2 * num_sites))
    matrix_z = galois.GF2.Zeros((len(z_checks), 2 * num_sites))

    # Fill the two arrows by projected multiplication.  The horizontal path applies g then f,
    # and the vertical path applies f then g.  The degree bound keeps the x index in range.
    # An intermediate j < 0 stays below zero, and j >= length_y can decrease by at most degree,
    # leaving it above the Z-check window.  Thus both paths give the final projection of fg and
    # cancel over GF(2).
    _fill_multiplication(matrix_x[:, :num_sites].T, support_g, x_checks, sites)
    _fill_multiplication(matrix_x[:, num_sites:].T, support_f, x_checks, sites)
    _fill_multiplication(matrix_z[:, :num_sites], support_f, sites, z_checks)
    _fill_multiplication(matrix_z[:, num_sites:], support_g, sites, z_checks)
    return TileMatrices(matrix_x, matrix_z, x_checks, z_checks, qubits)


def _integer(value: SupportsIndex) -> int:
    if isinstance(value, (bool, np.bool_)):
        raise TypeError("Patch sizes, degree, and exponents must be integers.")
    return operator.index(value)


def _validate_support(support: _Support, degree: int, name: str) -> tuple[_Site, ...]:
    exponents = tuple((_integer(a), _integer(b)) for a, b in support)
    if len(set(exponents)) != len(exponents):
        raise ValueError(f"Polynomial {name} has a repeated exponent pair.")
    if any(not (0 <= a <= degree and 0 <= b <= degree) for a, b in exponents):
        raise ValueError(f"Polynomial {name} exponents must lie between 0 and {degree}.")
    degree_x = max((a for a, _ in exponents), default=-1)
    degree_y = max((b for _, b in exponents), default=-1)
    if (degree_x, degree_y) != (degree, degree):
        raise ValueError(f"Polynomial {name} must have degree {degree} in each variable.")
    return exponents


def _fill_multiplication(
    matrix: galois.FieldArray,
    support: tuple[_Site, ...],
    sources: tuple[_Site, ...],
    targets: tuple[_Site, ...],
) -> None:
    target_rows = {site: row for row, site in enumerate(targets)}
    for column, (i, j) in enumerate(sources):
        for a, b in support:
            row = target_rows.get((i + a, j - b))
            if row is not None:
                matrix[row, column] = 1
