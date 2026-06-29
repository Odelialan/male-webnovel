---
name: male-webnovel-continuity-bible
description: Maintain and audit continuity for long-form Chinese male-oriented serial webnovels, including exact chapter ownership, titles, chapter boundaries, character facts and knowledge, timeline, volume arcs, power systems, artifacts, cultivation levels, foreshadowing, clue recovery, emotional debts, aliases, locations, and contradictions. Use when Codex needs to create/update a novel bible, track伏笔, verify章纲/正文 consistency, detect later-beat leakage, preserve canon during drafting or rewriting, or prevent long-series setting drift.
---

# Male Webnovel Continuity Bible

## Core Workflow

1. Extract facts from the current project and explicit user text.
2. Separate `Canon`, `Derived`, `Open`, `Conflict`, and `Retcon candidate`.
3. Record chapter state, characters, timeline, powers, locations, factions, clues, debts, and unresolved hooks.
4. Before drafting or rewriting, run a chapter-ownership audit:

```text
Target chapter title:
Target chapter core job:
Allowed target beats:
Previous ending to carry:
Next chapter reserved beats:
Existing target draft:
```

5. Report contradictions instead of silently repairing authorial choices.

## Source Authority

Use:

```text
Explicit user instruction
> exact target outline/existing target chapter
> previous chapter
> project style/config
> summaries/global outline
> derived inference
```

Exclude backups, deleted files, versions, and unrelated projects unless recovery work is requested.

## Canon Discipline

- `Canon`: explicitly stated in an authoritative current-project source.
- `Derived`: follows logically from canon.
- `Open`: possible but unconfirmed.
- `Conflict`: two authoritative sources disagree.
- `Retcon candidate`: may change only with author approval.

Track reader knowledge and character knowledge separately.

## Continuity Checks

Check:

- Exact target chapter number and title.
- Whether chapter 1 incorrectly assumes a previous hook.
- Whether chapter 2+ carries the actual previous ending.
- Whether the target outline is executed without importing the next chapter's reserved beat.
- Whether an existing target draft was read before rewrite.
- Character age, role, wound, ability, relationship, and knowledge.
- Location, travel time, elapsed time, and sequence.
- Power cost, cooldown, limitation, ownership, and prior use.
- Resource totals, debts, contracts, prices, land, inventory, and cultivation state when relevant.
- Whether emotion follows what the character knows.
- Whether a payoff has a prior plant.
- Whether a planted clue is closed, echoed, transformed, or advanced.

## Task Routing

- Read `references/bible-schema.md` for tables.
- Read `references/power-and-artifact-rules.md` for system consistency.
- Read `references/foreshadowing-ledger.md` for clue recovery.
- Use `$male-webnovel-chapter-writer` for full chapter drafting.
- Use `$male-webnovel-plot-engine` for outline or beat repair.
- Use `$male-webnovel-prose-reviser` for line-level rewriting after facts are locked.

## Output

For an audit:

```text
Blocking conflicts
- [Conflict] ...

Boundary leakage
- [Chapter N -> N+1] ...

Safe direct fixes
- ...

Author decision needed
- ...
```

Keep entries concise and cite the source file/chapter when available.
