# SPDX-License-Identifier: Apache-2.0

"""Check tile codes against hand-derived supports and binary CSS invariants."""

from collections.abc import Iterable
from typing import SupportsIndex

import galois
import numpy as np
import pytest

from qldpc import codes
from qldpc.codes import quantum
from qldpc.codes.quantum.tile import TileCode


def test_tile_code_fixture() -> None:
    """Reproduce the X and Z matrices of an 18-qubit patch."""
    f = ((0, 0), (1, 0), (1, 1))
    g = ((0, 0), (0, 1), (1, 1))
    assert codes.TileCode is quantum.TileCode is TileCode
    code = codes.TileCode(3, 3, f, g)

    # Translate (g, f) and the preimages under (f, g) by hand using the finite Tile complex
    # of Schropp's Fold-transversal Gates for Tile Codes.  Index h and v columns as 3*i+j
    # and 9+3*i+j, respectively, and omit sites outside the patch.
    x_supports = (
        (0, 9, 12),
        (0, 1, 3, 10, 12, 13),
        (1, 2, 4, 11, 13, 14),
        (2, 5, 14),
        (3, 12, 15),
        (3, 4, 6, 13, 15, 16),
        (4, 5, 7, 14, 16, 17),
        (5, 8, 17),
    )
    z_supports = (
        (0, 9, 10),
        (1, 10, 11),
        (0, 1, 3, 10, 12, 13),
        (1, 2, 4, 11, 13, 14),
        (3, 4, 6, 13, 15, 16),
        (4, 5, 7, 14, 16, 17),
        (6, 7, 16),
        (7, 8, 17),
    )
    for matrix, supports in ((code.matrix_x, x_supports), (code.matrix_z, z_supports)):
        assert isinstance(matrix, galois.GF2)
        assert matrix.shape == (8, 18)
        for row, support in zip(matrix, supports, strict=True):
            np.testing.assert_array_equal(np.flatnonzero(row), support)
        assert np.linalg.matrix_rank(matrix) == 8
    assert len(code) == 18
    assert code.dimension == 2
    assert not code.is_subsystem_code


def test_rectangular_tile_chain() -> None:
    """Identify the two boundary maps on a nonsquare patch and check clipping."""
    f = ((0, 0), (2, 0), (0, 2))
    g = ((1, 1), (2, 2))
    code = TileCode(np.int64(4), 5, iter(f), g)

    # The source fits 2 by 7 labels, the target 6 by 3, and each qubit block 4 by 5.
    chain = code.chain
    assert chain.dim(2) == 14
    assert chain.dim(1) == 40
    assert chain.dim(0) == 18
    np.testing.assert_array_equal(chain.op(2), code.matrix_x.T)
    np.testing.assert_array_equal(chain.op(1), code.matrix_z)

    # X images keep only y**0 terms at j=0 and only y**2 terms at j=6.
    np.testing.assert_array_equal(np.flatnonzero(code.matrix_x[0]), (20, 30))
    np.testing.assert_array_equal(np.flatnonzero(code.matrix_x[-1]), (19, 29))

    # The Z map clips the horizontal qubit images at (0, 0) and (3, 4) at opposite ends.
    np.testing.assert_array_equal(np.flatnonzero(code.matrix_z[:, 0]), (0, 6))
    np.testing.assert_array_equal(np.flatnonzero(code.matrix_z[:, 19]), (11,))

    # The xy term of g connects X check (0, 1) to h(1, 0) and v(0, 1) to Z check (1, 0).
    np.testing.assert_array_equal(np.flatnonzero(code.matrix_x[1]), (5, 21, 31))
    np.testing.assert_array_equal(np.flatnonzero(code.matrix_z[:, 21]), (3,))
    assert not np.any(code.matrix_z @ code.matrix_x.T)


def test_rank_deficient_tile_code() -> None:
    """Count logicals from the ranks when both sets of checks have redundant rows."""
    support = ((1, 1),)
    code = TileCode(3, 4, support, support)
    rank_x = np.linalg.matrix_rank(code.matrix_x)
    rank_z = np.linalg.matrix_rank(code.matrix_z)
    assert (rank_x, rank_z) == (8, 9)
    assert code.dimension == len(code) - rank_x - rank_z == 7


@pytest.mark.parametrize("length_x, length_y", [(2, 3), (3, 2)])
def test_invalid_tile_size(length_x: int, length_y: int) -> None:
    """Reject equality at either strict size boundary."""
    support = ((1, 1),)
    with pytest.raises(ValueError):
        TileCode(length_x, length_y, support, support)


@pytest.mark.parametrize(
    "f, g",
    [
        ((), ((1, 1),)),
        (((1, 1), (1, 1)), ((1, 1),)),
        (((1, 1), (-1, 0)), ((1, 1), (-1, 0))),
        (((1, 1), (0, -1)), ((1, 1), (0, -1))),
        (((0, 0),), ((0, 0),)),
        (((2, 1),), ((2, 1),)),
        (((1, 1),), ((1, 0),)),
        (((1, 1),), ((0, 1),)),
        (((1, 1),), ((2, 2),)),
    ],
)
def test_invalid_tile_supports(f: Iterable[tuple[int, int]], g: Iterable[tuple[int, int]]) -> None:
    """Require positive common bidegree and distinct nonnegative exponent pairs."""
    with pytest.raises(ValueError):
        TileCode(4, 4, f, g)


@pytest.mark.parametrize("length_x", [True, np.bool_(True), 3.0])
def test_noninteger_tile_size(length_x: SupportsIndex) -> None:
    """Require integer patch sizes."""
    support = ((1, 1),)
    with pytest.raises(TypeError):
        TileCode(length_x, 3, support, support)


def test_noninteger_tile_exponent() -> None:
    """Reject a Boolean exponent."""
    with pytest.raises(TypeError):
        TileCode(3, 3, [(1, 1)], [(1, 1), (0, True)])
