# SPDX-License-Identifier: Apache-2.0

"""Binary tile codes on open rectangular patches."""

import itertools
import operator
from collections.abc import Iterable
from typing import SupportsIndex

import galois
import numpy as np

from qldpc.objects import ChainComplex

from ..common import CSSCode

_Site = tuple[int, int]
_Support = Iterable[tuple[SupportsIndex, SupportsIndex]]


class TileCode(CSSCode):
    """Binary CSS stabilizer code defined by two polynomials on an open rectangular patch.

    Write L and M for the patch sizes and D for the common degree of both polynomials in each
    variable.  Each basis element ``x**i * y**(-j)`` is labeled by (i, j).  Multiplication by a
    term ``x**a * y**b`` sends (i, j) to (i + a, j - b), omitting sites outside the target grid.

    The check rows and qubit columns are ordered lexicographically in (i, j) within each grid:

    - X checks label the source of the complex with 0 <= i < L - D and 0 <= j < M + D.
    - Qubits have 0 <= i < L and 0 <= j < M, with all horizontal sites before all vertical sites.
    - Z checks label the target of the complex with 0 <= i < L + D and 0 <= j < M - D.

    This labeling gives the column-vector complex ``X checks -> qubits -> Z checks``, with maps
    ``matrix_x.T`` and ``matrix_z``.  The first map multiplies by g and f to give the horizontal
    and vertical components, respectively.  The second multiplies the horizontal component by f
    and the vertical component by g, then adds the projected results.

    The manuscript *Fold-transversal Gates for Tile Codes* labels the source Z and the target X.
    Check rows can be dependent.  The inherited CSS methods compute dimension and distance from
    these checks.

    For example, ``TileCode(3, 3, [(0, 0), (1, 0), (1, 1)], [(0, 0), (0, 1), (1, 1)])``
    builds an 18-qubit patch from f = 1 + x + xy and g = 1 + y + xy.

    References:

    - `Tile Codes: High-Efficiency Quantum Codes on a Lattice with Boundary
      <https://arxiv.org/abs/2504.09171>`__
    - `Logical Operators and Derived Automorphisms of Tile Codes
      <https://doi.org/10.1007/s00220-026-05672-8>`__

    Args:
        length_x: Number of sites along x, strictly greater than D + 1.
        length_y: Number of sites along y, strictly greater than D + 1.
        f: Distinct nonnegative integer exponent pairs (a, b) for the nonzero terms
            ``x**a * y**b`` of the first polynomial.  Each variable must reach degree D > 0.
        g: The second polynomial's exponent pairs, with the same bidegree (D, D) as f.
    """

    def __init__(
        self,
        length_x: SupportsIndex,
        length_y: SupportsIndex,
        f: _Support,
        g: _Support,
    ) -> None:
        # Validate both bidegrees and require a patch large enough for the finite complex.
        length_x, length_y = map(_integer, (length_x, length_y))
        support_f, (degree_x, degree_y) = _read_support(f, "f")
        support_g, bidegree_g = _read_support(g, "g")
        if not degree_x or degree_x != degree_y or bidegree_g != (degree_x, degree_y):
            raise ValueError("Both polynomials must have the same positive degree in x and y")
        degree = degree_x
        if min(length_x, length_y) <= degree + 1:
            raise ValueError("Both patch sizes must exceed the polynomial degree plus one")

        # Index the three terms of the complex in lexicographic order.
        x_checks = tuple(itertools.product(range(length_x - degree), range(length_y + degree)))
        sites = tuple(itertools.product(range(length_x), range(length_y)))
        z_checks = tuple(itertools.product(range(length_x + degree), range(length_y - degree)))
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
        super().__init__(matrix_x, matrix_z, is_subsystem_code=False)

    @property
    def chain(self) -> ChainComplex:
        """The chain complex with boundary maps d_1 = matrix_z and d_2 = matrix_x.T."""
        # CSSCode already checked commutation of these matrices.
        return ChainComplex([self.matrix_z, self.matrix_x.T], skip_validation=True)


def _integer(value: SupportsIndex) -> int:
    if isinstance(value, (bool, np.bool_)):
        raise TypeError("Patch sizes and exponents must be integers")
    return operator.index(value)


def _read_support(support: _Support, name: str) -> tuple[tuple[_Site, ...], _Site]:
    exponents = tuple((_integer(a), _integer(b)) for a, b in support)
    if not exponents:
        raise ValueError(f"Polynomial {name} has empty support")
    if len(set(exponents)) != len(exponents):
        raise ValueError(f"Polynomial {name} has a repeated exponent pair")
    if any(a < 0 or b < 0 for a, b in exponents):
        raise ValueError(f"Polynomial {name} has a negative exponent")
    return exponents, (max(a for a, _ in exponents), max(b for _, b in exponents))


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
