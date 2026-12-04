# Prompts

The original discovery and implementation requests are reproduced below. A single private filesystem path in the first request is marked as redacted. The requests are formatted as block quotes.

## Turn 1 — Discovery and planning

> Act as a senior AI engineering collaborator.
>
> This repository is part of my Personal AI Engineering Workspace. Its purpose is to develop practical expertise in Generative AI, Agentic AI and enterprise AI architecture through reproducible experiments, technical documentation, architectural patterns and public technical articles.
>
> For this task, perform discovery and planning only.
>
> 1. Inspect the current repository structure and Git status.
> 2. Locate and read the workspace-level AGENTS.md at [private path redacted], if accessible.
> 3. Identify any repository-specific instructions.
> 4. Summarise the repository's current state.
> 5. Propose a minimal, professional repository structure suitable for its stated purpose.
> 6. Explain the purpose of each proposed directory and file.
> 7. Identify any decisions that require my approval.
> 8. Explain any limitations or assumptions.
>
> Do not modify files, install dependencies, create commits or push changes.
>
> Present your findings and implementation plan for my review.

## Turn 2 — Approved implementation

> Thank you for the discovery and planning exercise. I approve the proposed minimal repository structure, with the following refinements.
>
> ## Approved architecture
>
> Use four primary content areas:
>
> - experiments/
> - examples/
> - architecture/
> - articles/
>
> Keep documentation, concepts and evaluation results alongside the work they describe. Avoid introducing shared infrastructure until concrete reuse justifies it.
>
> ## Implementation tasks
>
> 1. Review the existing staged and unstaged changes. Preserve existing user modifications.
> 2. Update the root README.md with:
>    - Project purpose and scope.
>    - Engineering philosophy.
>    - Repository organisation.
>    - Reproducibility and evaluation principles.
>    - Current project maturity.
>    - A section indexing experiments and technical publications.
> 3. Update the repository-level AGENTS.md:
>    - Make its essential instructions self-contained and suitable for a public repository.
>    - Incorporate relevant engineering principles from the shared workspace instructions.
>    - Do not make the repository dependent on a sibling repository or an absolute local filesystem path.
>    - Include repository-specific conventions for experiments, examples, architecture and articles.
> 4. Review .gitignore and propose any necessary additions while preserving existing user changes.
> 5. Establish our first experiment:
>
>    experiments/001-agentic-repository-bootstrap/
>    - README.md
>    - prompts.md
>    - observations.md
>    - evaluation.md
>
>    This experiment investigates how an AI coding agent discovers context, plans repository changes, follows constraints and implements an approved design.
>
>    Record the actual discovery and planning observations from our conversation. Clearly distinguish agent-reported results from independently verified results. Leave pending evaluations explicitly marked as pending.
> 6. Add minimal directory-level README files where useful to explain the purpose of the four primary content areas.
> 7. Do not remove the unused empty directories at this stage.
>
> ## Constraints
>
> - Do not introduce Python code, dependencies, frameworks or CI workflows yet.
> - Do not add a licence until explicitly approved.
> - Do not invent experiment results or observations.
> - Do not include private filesystem paths, credentials or employer-specific information in public documentation.
> - Do not stage, commit, push or publish changes.
> - Do not modify files outside this repository.
>
> ## Validation
>
> After implementation:
>
> - Review all created and modified files.
> - Check the consistency of documentation and internal links.
> - Report the resulting repository structure.
> - Show the Git status and summarise the changes.
> - Identify any outstanding decisions, limitations or validation steps.
>
> Proceed with the implementation within this approved scope.
