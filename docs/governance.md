# Skill governance

This repository defines scientific SOPs, evidence rules, artifacts, and evaluations. Deterministic search, parsing, downloading, citation validation, storage, and execution belong to `dsh-research-plugins`; do not duplicate their implementation or invent their schemas here.

All saved Markdown artifacts use [the shared front matter](../templates/artifact.md). A source record includes a stable source/artifact ID and a plugin-provided locator. Claims without adequate evidence are explicitly uncertain. Approval-required actions include installs, downloads, private-data access, paid/GPU resources, long jobs, and deletion or overwrite.

Create a new skill from [the template](../templates/SKILL.md), add a positive and a boundary/blocked fixture, then add its cases to the evaluation matrix.
