# New Chapter Protocol

Use this protocol for every new chapter, continuation, expansion, or full rewrite.

## 1. Retrieval Gate

Collect these sources before prose:

1. Exact target chapter outline or nearest explicit beat.
2. Existing target chapter, if present.
3. Previous chapter ending, except for chapter 1.
4. Next chapter outline or draft as a stop boundary.
5. Project style contract and `novel_config`.
6. Relevant character, setting, power, debt, clue, and relationship state.

Run `scripts/build_chapter_packet.py` when a project folder is available.

Treat these packet warnings as action items:

- `missing_exact_target_outline`: locate the outline manually or use a clearly identified inferred beat.
- `existing_target_chapter_detected_read_before_rewrite`: read it before drafting.
- `scan_truncated...`: rerun with a larger scan limit if required context is absent.

Do not use autosaves, versions, deleted files, or unrelated reference projects unless the user explicitly requests them.

## 2. Chapter Role Lock

Write this card internally:

```text
Target chapter:
Exact title:
Operation mode:
Chapter's one core job:
Allowed beats:
Reserved next-chapter beats:
Required opening:
Required endpoint:
Forbidden reveals:
```

The next chapter exists to define where this chapter stops. It is not a pool of extra material.

## 3. First-Chapter Exception

For chapter 1:

- Do not require a previous-chapter hook.
- Open with premise pressure, abnormality, conflict, or a costly decision.
- Deliver identity and world information through the current confrontation.
- Establish agency and the serial promise.
- Preserve delayed reveals assigned to chapters 2-3.

A strong chapter 1 may end after the protagonist refuses, survives, claims a goal, protects something, or discovers the first actionable question. It does not need to explain the full system.

## 4. Chapter 2+ Hook Carryover

For chapter 2 and later, respond to the exact previous ending by:

- continuing its pressure,
- answering it and exposing a deeper problem,
- showing its cost,
- or reframing it through a concrete contradiction.

Do not reset to unrelated scenery or background.

## 5. Existing-Draft Policy

If an exact target draft exists:

- `Polish`: preserve every fact, sequence, outcome, title, and endpoint.
- `Rewrite`: preserve chapter role and canon; change execution only.
- `Replace`: change plot only when the user explicitly authorizes it.
- `Continue`: begin after the draft's final line, not from a reconstructed version.

## 6. Movement Hierarchy

Prioritize:

1. Target outline fidelity.
2. Chapter-boundary fidelity.
3. Protagonist agency and visible consequence.
4. Mainline movement.
5. Supported subplot, emotion, humor, and foreshadowing.

A relationship shift, public reaction, resource change, or clue reframe may count as secondary movement. Do not import the next chapter's ledger scene, power awakening, villain reveal, or rescue merely to check a box.

## 7. Draft Packet

```text
Target chapter and title:
Operation mode:
Exact outline:
Existing draft:
Previous ending pressure:
Opening response:
Current time/location:
Characters and knowledge state:
Core chapter problem:
Protagonist decision:
Mainline change:
Secondary change:
Emotion carrier:
Humor carrier, if appropriate:
Foreshadowing used:
Payoff:
Cost:
Ending hook:
Reserved for next chapter:
Forbidden contradictions:
Length/style target:
```

## 8. Final Boundary Audit

Before output, verify:

- The heading matches the target chapter.
- The opening belongs to this chapter.
- Every major beat can be traced to the target outline or fixed canon.
- No later reveal was pulled forward without authorization.
- The ending stops where the next chapter is supposed to begin.
- Any added joke, emotion, explanation, or imagery serves the target chapter rather than expanding scope.
