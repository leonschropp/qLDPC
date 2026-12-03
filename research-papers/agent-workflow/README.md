# Working on Tile codes in this fork

From the repository root, give a new agent this initial instruction, with the task you want it to perform.

> Read AGENTS.md and research-papers/agent-workflow/README.md.
> Follow their reading order, then carry out the specified task in research-papers/agent-workflow/implementation-plan.md.

This explicit path makes the fork context discoverable even for a tool that only loads root instructions.
Read the [repository instructions](../../AGENTS.md) and [project goals](../../README.md#sec-goals), then the [math specification](math-spec.md) and [implementation plan](implementation-plan.md).
The plan ends with a complete first-task prompt.
For a review, give the reviewer its angle, the revision and working-tree scope, the coordinator’s brief, and the same reading order.

## Enter or build the environment

Run from the root of the worktree you intend to use.
For an already installed checkout, use:

```bash
source .venv/bin/activate
python -c 'from pathlib import Path; import qldpc; p = Path(qldpc.__file__).resolve(); assert p == Path("src/qldpc/__init__.py").resolve(), p; print(p)'
```

For a new environment, the [development installation](../../docs/source/contributing/index.rst#development-installation) takes its dependencies from [pyproject.toml](../../pyproject.toml).
Select a Python supported by that checkout (here 3.11 or newer) with venv and pip.
This shell block reproduces the tested interpreter choice with uv if needed, then uses the project’s editable pip install.

```bash
uv python install 3.12.15
"$(uv python find --system 3.12.15)" -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pip check
```

With a suitable Python already available, use `python3.12 -m venv .venv` in place of the first two commands.
On Void Linux check the active interpreter, architecture, and libc with `python3 -VV`, `uname -m`, and `ldd --version`.
Wheel availability can differ between glibc and musl.
A missing wheel may require native build tools or a supported interpreter/platform with wheels.
The verified host was Ubuntu 26.04, x86_64, glibc 2.43, with uv 0.13.5 and no pre-existing project environment.
System CPython 3.14.4 lacked ensurepip and its install attempted a NumPy 2.2.6 source build that failed during metadata generation.
User-local CPython 3.12.15 built relay-bp successfully.
For Neovim, set the language-server command to this worktree’s `.venv/bin/pylsp`.
Use `.venv/bin/python` for a separate Python interpreter setting.

[Installed versions](environment.txt) records the verified environment as distribution names and versions, including dev tools and transitive dependencies.
Refresh it with `python -m pip list --format=freeze > research-papers/agent-workflow/environment.txt` when recording a new baseline.
Installation requirements continue to live in pyproject.toml.

The full dev install pulls in beliefmatching through the relay-bp extra, which constrains NumPy to 2.2.6 or earlier.
With the recorded dev versions, mypy reports 122 existing errors in 35 files, including array-shape types and missing ndarray type arguments.
For a clean type-check baseline use the checkout’s separate [CI lint group](../../.github/workflows/continuous-integration.yaml) on CPython 3.14.
Build this environment once per worktree if needed.
The tested one used 3.14.4, NumPy 2.5.5, mypy 2.4.1, and checks-superstaq 0.5.70.

```bash
uv venv --seed --python 3.14 .venv/ci-lint
uv pip install --python .venv/ci-lint/bin/python -e . --group ci-lint
```

## Verify the checkout

Run the anytime checks individually and use the four test files for a targeted baseline.
The test wrapper sets the Numba thread limit and disables network sockets.

```bash
python checks/format_.py --check
python checks/lint_.py
MYPY_CACHE_DIR=.venv/mypy-ci-cache .venv/ci-lint/bin/python checks/mypy_.py
python checks/pytest_.py \
  src/qldpc/objects/complexes_test.py src/qldpc/codes/common_test.py \
  src/qldpc/math_test.py src/qldpc/circuits/encoding_test.py
python checks/coverage_.py -i
```

At the recorded revision the checkout import and pip dependency check passed.
Formatting and lint passed, CI-group mypy passed over 395 files, and the four targeted files passed all 153 tests.
Incremental coverage selected zero Python files for this documentation change.
The extended checks, notebook runs, and GAP integration runs are outside this baseline.

The test files exercise the interfaces that later tasks will use.

| Area | Source and invariant under test |
| --- | --- |
| [ChainComplex](../../src/qldpc/objects/complexes.py) | [Chain tests](../../src/qldpc/objects/complexes_test.py) check composition, incompatible maps, fields, and duals |
| [CSSCode](../../src/qldpc/codes/common.py) | [Code tests](../../src/qldpc/codes/common_test.py) check subsystem hints and validated logical representatives |
| [Finite-field and Pauli operations](../../src/qldpc/math.py) | [Math tests](../../src/qldpc/math_test.py) check signed symplectic conventions and the loss of Pauli phase in support vectors |
| [Logical tableau](../../src/qldpc/circuits/encoding.py) | [Encoding tests](../../src/qldpc/circuits/encoding_test.py) check signed logical Paulis and reject a physical Pauli that flips a stabilizer |

For a changed Python module, pass its co-located test file to `python checks/pytest_.py`.
The [validation guide](../../docs/source/contributing/index.rst#validation-commands) describes incremental coverage and the extended checks.
Stage new paths explicitly so the wrappers can discover them through Git.
Inspect the whole diff from the merge base for review, including unstaged edits to tracked files.
On a documentation-only diff, incremental coverage has no Python files to select.

## Source updates and Git boundaries

The fork baseline is `5d7e575ede9cd66933774038f29c2cf79908c8d3`.
The four source directories, including manuscript build products, are already in its history.
The manuscript is in [fold-transversal-gates-tile-codes](../fold-transversal-gates-tile-codes/).

To refresh the math context after an author revision:

```bash
git status --short --branch
git ls-tree HEAD:research-papers
git diff 5d7e575ede9cd66933774038f29c2cf79908c8d3 -- research-papers/fold-transversal-gates-tile-codes/
sha256sum research-papers/fold-transversal-gates-tile-codes/fold-transversal-tile.pdf
```

Read changed TeX and includes, inspect formulas and figures in the corresponding PDF, and update the source revision, theorem labels, hypotheses, and evidence in the math spec.
Check untracked chapter files shown by Git separately.
If the PDF and TeX describe different revisions, identify both and mark affected tasks provisional until reconciled.
Re-derive affected fixtures and signed logical claims before reusing them.

Keep papers, their build products, and these notes on the research fork.
For an eventual upstream contribution, start a separate worktree/branch at the verified current qLDPCOrg main revision and carry across only the reviewed library, test, and documentation changes.
A branch based on this fork’s main already contains the paper commit.
Inspect both `git diff --cached --name-status` before committing and the complete diff against the target base before proposing upstream work.
