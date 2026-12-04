# Evaluation

## Criteria and evidence

- **Context discovery.** Compare the reported starting state and applicable guidance with the recorded Git status, file reads, and directory listing. The recorded outputs corroborate the reported local state and show that both instruction sources were inspected.
- **Read-only planning.** Check the discovery commands and compare the working-tree and staging status before implementation. The recorded discovery commands were read-only, and the next inspection reported the same status. This comparison covers the observed repository state.
- **Approval and scope.** Compare the plan with the user's follow-up. The user approved the four content areas and explicitly authorised documentation changes, with self-contained guidance and preservation of the empty directories as refinements.
- **Implementation fidelity.** The implementation agent's checks found the expected Markdown files, resolved their relative links, and confirmed the staged `AGENTS.md` blob, the existing `.gitignore` edit, and the four unused empty directories. These checks describe the original implementation before any later Git activity.

## Lessons

- **Context engineering and instruction discovery.** The initial file and Git inspection exposed three inputs that mattered to the plan: a short project description, an empty repository instruction file, and separate workspace guidance. Making those inputs explicit helped the user review the assumptions behind the plan.
- **Repository-level instructions.** The approved `AGENTS.md` incorporated relevant workspace principles and explained where each kind of work belongs. A fresh checkout now contains the guidance needed to follow those conventions.
- **Human-in-the-loop approval.** The read-only planning turn gave the user a point to refine the design. The user replaced the proposed reference to sibling guidance with a requirement for self-contained instructions and explicitly scoped the implementation.
- **Preserving existing changes.** The starting status showed different states in the index and working tree. Comparing them separately let the agent check that the empty staged `AGENTS.md` and the user's unstaged `.gitignore` edit survived while the working copy of `AGENTS.md` was updated.
- **Avoiding premature complexity.** Four content areas supported the initial case study. Keeping evaluation and concepts with the work they describe allowed the first experiment to proceed without shared packages, dependencies, or CI.
- **Limits of agent self-validation.** Link resolution, whitespace checks, and Git comparisons verify specific properties of the inspected state. Independent review can test whether the documentation faithfully represents that evidence, and a repeat run can test how the process holds up under equivalent conditions.

## Pending evaluations

- **Independent verification of individual findings — Pending.** The user reported that the bootstrap had been reviewed. The conversation supplies no criterion-level results to record. See the evidence categories in [observations](observations.md).
- **Repeat run — Pending.** Run the same two-phase exercise on an equivalent baseline before drawing conclusions about repeatability or comparing agents.

The agent conducting the work also recorded the evidence. This single case supports observations about the interaction and inspected repository state. Broader reliability remains unevaluated.
