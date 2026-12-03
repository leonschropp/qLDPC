# Implementing the finite Tile complex

Each task below can be assigned to one writer and reviewed on its own.
Start with the [mathematical specification](math-spec.md) and the [checkout and checks](README.md).
Use the construction domain in Notation A.5 throughout.

## 1. Establish a hand-checked 18-qubit fixture

**Input.** Use the proposed $D=1$, $L=M=3$, $f=1+x+xy$, $g=1+y+xy$ patch, Notation 1.8’s physical order, and lexicographic check rows.
Work in the fork’s research directory.
First specialize Proposition 1.6 to displacement lists for a single interior X-check and Z-check.
Translate those lists by hand on a labeled grid and discard qubits outside the patch.
Record the resulting support table before computing the matrices.

**Accept** when a separate evaluation of the two polynomial maps agrees entry by entry with the hand table, including opposite boundaries.
Both routes start from the manuscript’s definition and independently test its implementation.
Check the $8\times18$ shapes, both ranks 8 over $\mathbb F_2$, commutation, and $k=2$ against the worked example.
Use exact field elimination.
The fixture is a one-instance specification, with no family API.
Run the baseline tests in the README and any new fixture test by its file path.

## 2. Construct the general rectangular matrices on the fork

**Prerequisite and output.** Starting from the accepted fixture and A.5–A.11, take $D,L,M$ and the binary polynomial supports to ordered $H_X,H_Z$ and their index labels.
Keep the first implementation private to the research work.
Specify the input representation and how it enforces degree, coefficient, and size constraints before writing the constructor.

**Accept** when the untouched fixture passes and a nonsquare patch has the expected unequal endpoint sizes.
Test both clipping directions and $H_X H_Z^T=0$ over the field.
Exercise the rejection of each enforced input constraint, including $D=0$, equality at either strict size boundary, and a polynomial missing degree $D$ in one variable.
Include a rank-deficient allowed input when testing $k$ so that a hard-coded $2D^2$ fails.
Keep the projection argument alongside any general commutation guarantee.
Run the constructor’s focused tests, the chain/CSS baselines, and drafting checks.

## 3. Integrate with qLDPC

**Prerequisite and output.** Once matrix behavior and the intended public input have been reviewed, propose a construction module under `src/qldpc/codes/quantum/` and the public exports required by the [implementation standard](../../docs/source/contributing/standards/implementation.rst).
Use `galois.GF2` matrices and `qldpc.codes.CSSCode(H_X, H_Z, is_subsystem_code=False)`.
Explicitly requesting a stabilizer code makes a commutation error fail.
At the chain interface this presentation is `qldpc.objects.ChainComplex([H_X, H_Z.T])`, with `op(1)` and `op(2)` acting on columns in decreasing chain degree.
The source’s degree $-i$ is qLDPC chain degree $i$ here.
The finite patch needs truncated multiplication.
The `BBCode` constructor uses cyclic shifts for its periodic boundaries.

**Accept** when imports through the agreed entry points work, public checks reproduce the accepted matrices, and a dimension recomputed from their field ranks agrees with the code.
Use co-located tests and include the literature reference, validation domain, and boundary and ordering conventions in the docstring.
Run the new module’s test file, `python checks/coverage_.py -i`, and the anytime checks from the README.
Decide the public interface at this stage.

## Evidence and review

Exact support, commutation, and rank checks certify properties of the evaluated matrices.
Record the parameter range of any finite sweep.
Use a general argument, such as the boundary projection calculation in the math spec, for a family-wide guarantee.

Use one coordinator/writer and the checkout’s [review procedure](../../docs/source/contributing/reviewing.rst).
Select when and which review to run under the [root instructions](../../AGENTS.md).
When a review is called for, general constructions and public additions suit full review.
For each full-review round assign fresh read-only reviewers separately to mathematical correctness, testing, and the applicable writing, code, clarity, simplicity, or API angles.
Give each reviewer the scope, decisions, earlier findings and dispositions, and the anytime and incremental coverage results.
Reviewers read changed files whole and report each finding with location, consequence, evidence, and a suggested fix, marking significance by the procedure.
Quick reviews use one fresh reviewer per round.
The coordinator revises and runs the next round when required.
Use separate worktrees and editable environments for concurrent writers so one install cannot target another writer’s checkout.
Reviewers can read a shared worktree while its contents are stable.

## First task prompt

> From the qLDPC repository root, read AGENTS.md and research-papers/agent-workflow/README.md, then follow task 1 in implementation-plan.md and its linked math-spec.md.
> Prepare the 18-qubit geometric fixture for D=1, L=M=3, f=1+x+xy, g=1+y+xy in fork-local research files.
> Read the check displacements from Proposition 1.6 and translate and clip them by hand on a labeled grid.
> Record the X- and Z-check supports, including opposite boundaries, before comparing them entry by entry with a separate matrix computation from the same definition.
> Verify the two field ranks, commutation, and the dimension against the worked example, documenting which evidence comes from which route.
> Limit the change to this single fixture and its verification, and report drafting checks and review findings.
