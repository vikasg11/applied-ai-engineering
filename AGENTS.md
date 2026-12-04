# Repository guidance

This repository develops practical expertise in generative AI, agentic AI, and enterprise AI architecture through experiments, reference examples, design documentation, and technical writing.

## Working in this repository

- Inspect the repository and Git status before proposing changes. Preserve existing user work, including staged and unstaged edits.
- Follow the requested scope. Break complex work into verifiable steps and explain significant trade-offs. Obtain approval before destructive operations or major architecture changes. Stage, commit, push, or publish only with explicit authorisation.
- Prefer simple, maintainable designs and concrete tests. Use typed Python by default when implementation begins and record the environment needed to reproduce it. Add shared infrastructure when multiple pieces of work demonstrate a concrete need for it.
- Consider security, privacy, performance, cost, and observability where relevant. Keep credentials, private local paths, confidential material, and restricted datasets out of repository content. Check ownership, licensing, and attribution before including third-party materials.
- Review affected files, run applicable checks, and report the results, limitations, and pending work. Support factual claims with evidence and distinguish direct checks from reported outcomes.

## Content conventions

- **`experiments/`** gives each investigation a numbered, descriptive directory. State its question and method, record the inputs and conditions, keep observations and evaluations alongside it, and mark unresolved checks as pending. Preserve failures and lessons that affect interpretation.
- **`examples/`** holds independently usable reference implementations. Document prerequisites, setup, usage, expected output, and how to verify it. State any limits on production use.
- **`architecture/`** holds designs and reusable patterns. Explain context, constraints, and trade-offs. Record significant repository design decisions in architecture decision records.
- **`articles/`** holds publication drafts and supporting material. Link factual claims to their sources or supporting repository evidence. Record publication links after release.

Keep concepts, technical notes, and evaluation results with the content they support. Use relative links for references within the repository.
