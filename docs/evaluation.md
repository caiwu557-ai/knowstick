# Evaluation / 质量评估

**Status: the original 15 regression scenarios are specifications, not recorded passes.**

## Structure check

`python3 scripts/check.py` checks packaging, linked reference paths, consistent manifests, the 15 test IDs and common secret patterns. It is not proof of teaching accuracy or security.

## Model regression

Run T01–T15 from [tests/regression.md](../tests/regression.md) in a clean session on the target host/model. Record: model and settings, date, prompt, complete raw response, acceptance criteria met/unmet and hard-gate violations. Interactive tests need subsequent learner responses. Re-test after instructional changes and publish actual results. Unexecuted tests must be marked **not tested**.

## Real learner outcomes

Research on curiosity, mnemonics or retrieval does not validate the integrated KnowStick package. To claim educational efficacy, control for learner preparation, material difficulty, time on task, and scoring methods; compare against a suitable control. Record unaided immediate/delayed recall, errors, unexpected transfer and attrition. Small pilots support iteration only.
