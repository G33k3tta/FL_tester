# FictionLab Tester for Codex

API-key-free playtesting and evaluation for interactive-fiction scenarios running on FictionLab.

## What it does

- Drives a live FictionLab scenario through Codex's in-app browser.
- Supports natural, stress-test, and manual player modes.
- Grades every turn with the FictionLab Tester v2.8.1 rubric.
- Reviews scenario architecture separately from prose quality.
- Produces a standalone HTML report without storing an OpenAI API key.

## Install

Install this repository as a local Codex plugin, start a new Codex thread, and invoke `$fictionlab-test`. The workflow uses your existing Codex session; it does not call `api.openai.com` or request an API key.

## Example

> Use $fictionlab-test to stress-test my current FictionLab scenario for six turns and create a report.
