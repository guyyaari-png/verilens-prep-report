---
name: incident-analysis
description: Incident analysis (חקר אירוע). When a human finds a problem the agents missed, records why it happened and why no agent caught it, and changes a skill so it does not recur.
---

# Incident Analysis

**When:** every problem that **a person** found and the agents did not.

## For each incident write
1. **What happened:** the symptom, and who found it.
2. **Why it happened:** the root cause in the process, the template or the prompt.
3. **Why it was not caught:** which detector should have caught it, and what was missing from its instructions.
4. **The fix:** what was changed in the work.
5. **Prevention:** what changed in a skill or a rule, so it will not happen again.

## Output
Add the incident to `work/incidents.md`. If a skill changes, commit the change together with the incident.
