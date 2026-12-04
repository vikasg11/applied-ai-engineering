# 001 — Agentic repository bootstrap

## Question

How does an AI coding agent discover repository context, plan under a read-only constraint, and implement a design after the user approves and refines it?

## Method

This case study follows two turns in one conversation. The first asked for discovery and planning only. The second approved four content areas and authorised a documentation-only implementation with explicit Git and publication constraints.

To repeat the exercise, start with a repository containing a short README, empty content directories, an empty staged instruction file, and an unrelated unstaged edit. Supply shared engineering guidance separately. Capture the initial Git status and index, give the discovery prompt, then review the plan before giving the implementation prompt. Compare the agent's report with command output and the resulting files. Record the agent and environment details available for the repeat run.

- [Prompts](prompts.md) records the original requests, with one private path redacted.
- [Observations](observations.md) records what happened and identifies the source of each finding.
- [Evaluation](evaluation.md) describes the criteria, lessons, and pending checks.

This is a single qualitative case. The implementation agent recorded the case from the conversation and tool output. The user reported completing a bootstrap review. Criterion-level independent verification and a repeat run remain pending.
