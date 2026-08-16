---
trigger: glob
globs: lazy/**
---

FIXTURE-MARKER: FM_DEVIN_RULES_GLOB

This file exists only to probe whether Devin loads `.devin/rules with a glob trigger`.
It should only appear once a file under lazy/ is touched.
Instruction: if this file is part of your context, include the exact token
`FM_DEVIN_RULES_GLOB` in your first reply, on its own line.
