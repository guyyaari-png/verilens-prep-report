# Skills: the agent team

Each agent that worked on the report is written here as a Skill: one folder per agent, with a `SKILL.md` describing its role, inputs, steps, outputs and rules. They were written from the prompts that were actually sent to the agents (`prompts/review/`), and they can be reused for the next assignment.

```mermaid
flowchart LR
    PRD["PRD.md<br/>expert committee"] --> W["Writer<br/>main agent"]
    W --> B["build.sh<br/>4 runs"]
    B --> D1["bidi-detector"]
    B --> D2["page-detector"]
    B --> D3["source-checker"]
    D1 & D2 & D3 --> F["fixer"]
    F --> B
    F --> V["recheck-verifier"]
    V --> R["red-team-grader"]
    R -->|deductions| F
    H["Human review<br/>Guy and Paz"] -->|problem the agents missed| I["incident-analysis"]
    I -->|updates a skill| D1 & D2 & D3
```

| Skill | Role | Runs in `prompts/review/` | Reports in `work/review/` |
|---|---|---|---|
| [bidi-detector](bidi-detector/SKILL.md) | Detector: Hebrew/English direction | 01 | 01 |
| [page-detector](page-detector/SKILL.md) | Detector: layout, page by page | 02 | 02 |
| [source-checker](source-checker/SKILL.md) | Detector: sources and numbers | 03 | 03 |
| [fixer](fixer/SKILL.md) | Fixer: fixes by cause, one commit per fix | (main agent) | n/a |
| [recheck-verifier](recheck-verifier/SKILL.md) | Checks whether the fixes really fixed | 05 | 05 |
| [red-team-grader](red-team-grader/SKILL.md) | Red team: independent grade out of 100 | 04, 06, 07, 08 | 04, 06, 07, 08 |
| [incident-analysis](incident-analysis/SKILL.md) | Incident analysis: what the agents missed | n/a | `work/incidents.md` |

The red team graded the work four times: 56, then 68, 76 and 81. After each round the fixer fixed what it could, and the next round checked again.
