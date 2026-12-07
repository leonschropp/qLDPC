# Working on Tile codes in this fork

Start Codex from the trusted research fork root so it discovers the project skill and named roles.

```bash
codex '$tile-workflow Resume the current Tile-code task. Use the named planner, coder, and fresh reviewers.'
```

For planning alone, ask for a “brief and independent critique only.” The coordinator reads the [repository instructions](../../AGENTS.md), [project goals](../../README.md#sec-goals), [math specification](math-spec.md), and [current handoff](implementation-plan.md#current-handoff).
With another client, explicitly supply those paths and [.agents/skills/tile-workflow/SKILL.md](../../.agents/skills/tile-workflow/SKILL.md). The role instructions are in [.codex/agents](../../.codex/agents).

<a name="sec-working-manuscript"></a>
### Reading the working manuscript

The research fork’s local symlink `research-papers/fold-transversal-gates-tile-codes` points to the author’s private working directory.
Git ignores the symlink, so a fresh research checkout needs its own local link.
The [main TeX file](../fold-transversal-gates-tile-codes/fold-transversal-tile.tex) lists the chapters in reading order with `\subfile`.
For the finite complex, consult the [Tile-code chapter](../fold-transversal-gates-tile-codes/subfiles/tile-codes.tex) and the [Čech calculation](../fold-transversal-gates-tile-codes/subfiles/cech-calculation.tex), or read the [compiled PDF](../fold-transversal-gates-tile-codes/fold-transversal-tile.pdf).

Run this in the research checkout to open the main source and print the absolute path to give the planner, coder, or reviewer, including workers in other worktrees.

```bash
paper="$(git rev-parse --show-toplevel)/research-papers/fold-transversal-gates-tile-codes"
head -c 1 "$paper/fold-transversal-tile.tex" >/dev/null && printf '%s\n' "$paper/fold-transversal-tile.tex"
```

If the link’s destination is missing inside a sandbox, mount the directory shown by `readlink "$paper"` there at the same path, read-only.
Keep the draft out of qLDPC commits.
Tasks covered by the tracked math specification and fixture can proceed while the draft is unavailable.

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

Run the anytime checks individually and use the three test files for a targeted baseline.
The test wrapper sets the Numba thread limit and disables network sockets.

```bash
python checks/format_.py --check
python checks/lint_.py
MYPY_CACHE_DIR=.venv/mypy-ci-cache .venv/ci-lint/bin/python checks/mypy_.py
python checks/pytest_.py \
  src/qldpc/objects/complexes_test.py src/qldpc/codes/common_test.py \
  src/qldpc/math_test.py
python checks/coverage_.py -i
```

At the recorded revision the checkout import and pip dependency check passed.
Formatting and lint passed, CI-group mypy passed over 395 files, and the three targeted files passed all 124 tests.
Incremental coverage selected zero Python files for this documentation change.
The extended checks, notebook runs, and GAP integration runs are outside this baseline.

The test files exercise the interfaces that later tasks will use.

| Area | Source and invariant under test |
| --- | --- |
| [ChainComplex](../../src/qldpc/objects/complexes.py) | [Chain tests](../../src/qldpc/objects/complexes_test.py) check composition, incompatible maps, fields, and duals |
| [CSSCode](../../src/qldpc/codes/common.py) | [Code tests](../../src/qldpc/codes/common_test.py) check subsystem hints and validated logical representatives |
| [Finite-field linear algebra](../../src/qldpc/math.py) | [Math tests](../../src/qldpc/math_test.py) check field selection and basis operations |

For a changed Python module, pass its co-located test file to `python checks/pytest_.py`.
The [validation guide](../../docs/source/contributing/index.rst#validation-commands) describes incremental coverage and the extended checks.
Stage new paths explicitly so the wrappers can discover them through Git.
Inspect the whole diff from the merge base for review, including unstaged edits to tracked files.
On a documentation-only diff, incremental coverage has no Python files to select.

## Research fork and upstream worktree

Before public integration, inspect `git remote -v`. If the canonical remote is absent, add it once. Verify its URL, fetch main, and create the contribution branch from that revision.

```bash
git remote add upstream https://github.com/qLDPCOrg/qLDPC.git  # once
git remote get-url upstream
git fetch upstream main:refs/remotes/upstream/main
git worktree add -b tile-code ../qLDPC-tile-pr upstream/main
codex --add-dir ../qLDPC-tile-pr '$tile-workflow Plan integration in ../qLDPC-tile-pr. Read the handoff here.'
```

Give workers both absolute paths. In the target worktree read its own AGENTS.md and standards, build its own editable environment as above, and check its import path. Carry across only agreed library code, self-contained tests, and public documentation. In that worktree run the drafting checks and `python checks/coverage_.py -i upstream/main`. Inspect `git status --short`, `git diff --cached --name-status` before committing and `git diff --name-status upstream/main...HEAD` for the whole proposed contribution. The user decides when to publish.
