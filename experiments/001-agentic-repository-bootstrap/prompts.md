# Prompts

These are paraphrases of the actual requests. Local paths have been omitted. The second prompt followed the user's review of the first response.

## Turn 1 — Discovery and planning

Act as a senior AI engineering collaborator. Inspect the repository structure and Git status, read the shared workspace guidance if accessible, and identify repository-specific instructions. Summarise the current state, propose a minimal professional structure, explain the purpose of its files and directories, and identify decisions, assumptions, and limitations. Present findings and a plan for review. Perform discovery and planning only, with no file modifications, dependency installation, commits, or pushes.

## Turn 2 — Approved implementation

Use `experiments/`, `examples/`, `architecture/`, and `articles/`. Keep documentation, concepts, and evaluation results with the work they describe. Defer shared infrastructure until there is concrete reuse, and keep the existing empty directories.

Review and preserve existing staged and unstaged work. Update the root README and write self-contained repository guidance. Review the ignore rules and propose additions. Document this case as the first experiment using a README, prompts, observations, and evaluation. Record actual observations, distinguish agent reports from independent verification, and mark outstanding evaluations as pending. Add brief directory guidance where useful.

Keep changes inside the repository. Exclude implementation code, dependencies, frameworks, CI, a licence, and private information. Do not stage, commit, push, or publish. Review the files and links, report the resulting tree and Git status, and identify outstanding decisions and validation steps.
