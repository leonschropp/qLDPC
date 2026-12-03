# Implementing the finite Tile complex and its first fold

Each task below can be assigned to one writer and reviewed on its own.
Start with the [mathematical specification](math-spec.md) and the [checkout and checks](README.md).
The proposed first input satisfies the manuscript’s literal hypotheses and remains usable while questions about a larger family are open.

## 1. Establish an independent 18-qubit fixture

**Input.** Use the proposed $D=1$, $L=M=3$, $f=1+x+xy$, $g=1+y+xy$ patch, Notation 1.8’s physical order, and lexicographic check rows.
Work in the fork’s research directory.
Produce a labeled support list for each sector by placing the two geometric tiles on paper or on a grid, clipping their edges, then relabeling as in the specification.
Record how the independent reader can reconstruct the table.

**Accept** when a second derivation from Proposition 1.6 agrees entry by entry with the precomputed supports, including opposite boundaries.
Check the $8\times18$ shapes, both ranks 8 over $\mathbb F_2$, commutation, and $k=2$ against the hand argument.
Use exact field elimination.
The fixture is a one-instance specification, with no family API.
Run the baseline tests in the README and any new fixture test by its file path.

## 2. Construct the general rectangular matrices on the fork

**Prerequisite and output.** Starting from the accepted fixture and A.5–A.11, take $D,L,M$ and the binary polynomial supports to ordered $H_X,H_Z$ and their index labels.
Keep the first implementation private to the research work.
Specify the input representation and how it enforces degree, coefficient, and size constraints before writing the constructor.

**Accept** when the untouched fixture passes, the 72-qubit comparison agrees on all labeled supports after the documented translation, and one nonsquare patch exercises the unequal endpoint sizes.
Test both clipping directions and $H_X H_Z^T=0$ over the field.
Exercise the rejection of each enforced input constraint, including $D=0$, equality at either strict size boundary, and a polynomial missing degree $D$ in one variable.
Include a rank-deficient allowed input when testing $k$ so that a hard-coded $2D^2$ fails.
Keep the projection argument alongside any general commutation guarantee.
Run the constructor’s focused tests, the chain/CSS baselines, and drafting checks.
Any extension to smaller patches or different boundaries needs its own specification.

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

## 4. Specify one logical basis and implement one Hadamard fold

**Prerequisite.** Use the accepted square fixture and Corollary 2.6.
First record ordered rows $L_X,L_Z$ as physical representatives with positive generator signs.
Check $H_Z L_X^T=H_X L_Z^T=0$ (both products vanish) and $L_X L_Z^T=I_k$.
Use `code.set_logical_ops_xz(L_X, L_Z)` with validation.
The [CSS implementation](../../src/qldpc/codes/common.py) returns $k\times n$ rows for `get_logical_ops(Pauli.X)` or `Pauli.Z`; unqualified, it returns X rows then Z rows in $[x\mid z]$ columns.
If the author wants the boundary-strip basis, verify the supporting theorem’s hypotheses and translate its representatives first.

**Input and output.** Map each qubit $(s,i,j)$ to $(s,j,i)$ and each endpoint index to its transpose.
Verify both chain squares, bijection, and involution.
For the 18-qubit fixture the physical recipe is H on 18 qubits and six disjoint SWAPs, with six fixed sites.
Produce a binary unitary Stim circuit and its signed logical tableau in the declared basis.

**Accept** the physical circuit when its tableau sends each single-qubit $X_q$ to $+Z_{d(q)}$ and $Z_q$ to $+X_{d(q)}$, where $d=d_{ZX}$.
To verify the encoded action, check that every positive stabilizer generator conjugates to a product of the original signed generators and that all $2k$ logical images agree with independent predictions modulo those signed stabilizers.
For the oracle, exchange X/Z on the transposed supports by hand and express the results in the fixed basis before comparing with the circuit.
Use exact Pauli multiplication including signs when reconstructing products.
Compare the full result with `qldpc.circuits.get_logical_tableau(code, circuit)` in its default fixed-code mode.
Keep the signs in Stim strings or tableaus because `qldpc.math.string_to_op` drops phase.
A negative test inserting a detectable Pauli should fail codespace preservation even if the unsigned stabilizer supports agree.
Run the fold test, the encoding/tableau baseline, incremental coverage, and the anytime checks.
Treat phase folds in Theorems 2.8–2.10 as separate later tasks with different sign obligations.

## Evidence and review

Exact field identities and signed Pauli identities certify each evaluated instance.
A hand fixture or literal geometric drawing supplies an independent oracle.
Record the parameter range of any finite sweep and the algorithm and seed of any heuristic search.
A found logical of weight $w$ supplies an upper bound on distance.
An equality needs matching lower evidence.
Only a general argument with its hypotheses can justify a family-wide guarantee.

Use one coordinator/writer and the checkout’s [review procedure](../../docs/source/contributing/reviewing.rst).
Select when and which review to run under the [root instructions](../../AGENTS.md).
When a review is called for, general constructions, fold claims, and public additions suit full review.
For each full-review round assign fresh read-only reviewers separately to mathematical correctness, testing, and the applicable writing, code, clarity, simplicity, or API angles.
Give each reviewer the scope, decisions, earlier findings and dispositions, and the anytime and incremental coverage results.
Reviewers read changed files whole and report each finding with location, consequence, evidence, and a suggested fix, marking significance by the procedure.
Quick reviews use one fresh reviewer per round.
The coordinator revises and runs the next round when required.
Use separate worktrees and editable environments for concurrent writers so one install cannot target another writer’s checkout.
Reviewers can read a shared worktree while its contents are stable.

## Questions for the author

- Does A.5 describe the whole intended first constructor, including pairs with deficient endpoint ranks, or is a corner or topological-order condition part of its domain?
  The fixture and first prototype can use A.5 literally and derive every rank.
- Is the proposed $j$-fastest ordering of check rows suitable for exchanging fixtures, and is there an existing hand-labeled instance or a newer complete TeX tree that should take priority?
- Is a declared symplectic basis sufficient for the first fold, or should its signed logical tableau be reported in specific boundary representatives?
  Construction and physical-orbit checks can proceed independently of this choice.

## First task prompt

> From the qLDPC repository root, read AGENTS.md and research-papers/agent-workflow/README.md, then follow task 1 in implementation-plan.md and its linked math-spec.md.
> Prepare the 18-qubit geometric fixture for D=1, L=M=3, f=1+x+xy, g=1+y+xy in fork-local research files.
> List the labeled X and Z supports independently of the polynomial maps, including the boundary anchors, and compare them entry by entry with a separate specialization of Proposition 1.6.
> Verify the two field ranks, commutation, and the dimension against the hand derivation, documenting which evidence comes from which route.
> Limit the change to this single fixture and its verification, and report drafting checks and review findings.
