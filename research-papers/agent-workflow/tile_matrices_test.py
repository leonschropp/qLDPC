# SPDX-License-Identifier: Apache-2.0

"""Check the finite Tile matrices against exact supports and binary invariants."""

import itertools
from typing import SupportsIndex

import galois
import numpy as np
import pytest
from tile_matrices import build_tile_matrices

from qldpc.codes import CSSCode


def test_tile_matrices_match_fixture() -> None:
    """Reproduce the fixture's hand-translated 18-qubit supports in order."""
    # Import after collection so modular coverage attributes the fixture to its own test file.
    from tile_fixture_test import _X_SUPPORTS, _Z_SUPPORTS

    f = ((0, 0), (1, 0), (1, 1))
    g = ((0, 0), (0, 1), (1, 1))
    checks = build_tile_matrices(1, 3, 3, f, g)

    for matrix, supports in ((checks.matrix_x, _X_SUPPORTS), (checks.matrix_z, _Z_SUPPORTS)):
        assert isinstance(matrix, galois.GF2)
        assert matrix.shape == (8, 18)
        for row, support in zip(matrix, supports, strict=True):
            np.testing.assert_array_equal(np.flatnonzero(row), support)


def test_rectangular_checks() -> None:
    """Check unequal endpoint sizes, index order, and clipping at both ends of each arrow."""
    f = ((0, 0), (2, 0), (0, 2))
    g = ((0, 1), (2, 2))
    checks = build_tile_matrices(np.int64(2), 4, 5, iter(f), g)

    # The source fits 2 by 7 labels, the target 6 by 3, and each qubit block 4 by 5.
    assert checks.x_checks == tuple(itertools.product(range(2), range(7)))
    assert checks.z_checks == tuple(itertools.product(range(6), range(3)))
    assert checks.qubits == tuple(itertools.product(("h", "v"), range(4), range(5)))
    assert checks.matrix_x.shape == (14, 40)
    assert checks.matrix_z.shape == (18, 40)

    # The X-check images keep only y**0 terms at j=0 and only y**2 terms at j=6.
    np.testing.assert_array_equal(np.flatnonzero(checks.matrix_x[0]), (20, 30))
    np.testing.assert_array_equal(np.flatnonzero(checks.matrix_x[13]), (19, 29))

    # The horizontal qubit images at (0, 0) and (3, 4) clip at opposite boundaries.
    np.testing.assert_array_equal(np.flatnonzero(checks.matrix_z[:, 0]), (0, 6))
    np.testing.assert_array_equal(np.flatnonzero(checks.matrix_z[:, 19]), (11,))
    assert not np.any(checks.matrix_z @ checks.matrix_x.T)


def test_rank_deficient_patch() -> None:
    """A shared monomial can give redundant checks at both ends of the complex."""
    support = ((1, 1),)
    checks = build_tile_matrices(1, 3, 4, support, support)
    assert np.linalg.matrix_rank(checks.matrix_x) == 8
    assert np.linalg.matrix_rank(checks.matrix_z) == 9
    code = CSSCode(checks.matrix_x, checks.matrix_z, is_subsystem_code=False)
    assert code.dimension == 7


@pytest.mark.parametrize("degree, length_x, length_y", [(0, 3, 3), (1, 2, 3), (1, 3, 2)])
def test_invalid_patch_sizes(degree: int, length_x: int, length_y: int) -> None:
    """Reject nonpositive degree and equality at either strict size boundary."""
    support = ((degree, degree),)
    with pytest.raises(ValueError):
        build_tile_matrices(degree, length_x, length_y, support, support)


@pytest.mark.parametrize("degree", [True, np.bool_(True), 1.0])
def test_noninteger_degree(degree: SupportsIndex) -> None:
    """Require integer input for patch parameters."""
    support = ((1, 1),)
    with pytest.raises(TypeError):
        build_tile_matrices(degree, 3, 3, support, support)


@pytest.mark.parametrize(
    "f, g",
    [
        ((), ((1, 1),)),
        (((1, 1), (1, 1)), ((1, 1),)),
        (((1, 1),), ((1, 1), (-1, 0))),
        (((1, 1),), ((1, 1), (0, 2))),
        (((0, 1),), ((1, 1),)),
        (((1, 1),), ((1, 0),)),
    ],
)
def test_invalid_supports(f: tuple[tuple[int, int], ...], g: tuple[tuple[int, int], ...]) -> None:
    """Reject zero, repeated terms, and supports outside the required bidegree."""
    with pytest.raises(ValueError):
        build_tile_matrices(1, 3, 3, f, g)


def test_noninteger_exponent() -> None:
    """Reject a Boolean exponent."""
    invalid: tuple[tuple[SupportsIndex, SupportsIndex], ...] = ((1, 1), (0, True))
    with pytest.raises(TypeError):
        build_tile_matrices(1, 3, 3, ((1, 1),), invalid)
