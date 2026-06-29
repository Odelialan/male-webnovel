---
name: male-webnovel-prose-reviser
description: Rewrite, polish, draft, and diagnose Chinese male-oriented webnovel prose while preserving exact facts, chapter title, chapter role, endpoint, and neighboring-chapter boundaries. Use when text must follow a project-specific prose style, strengthen emotion or controlled humor, remove stiffness/AI tone, improve dialogue and rhythm, or turn rough scene text into natural serialized prose without leaking later plot beats.
---

# Male Webnovel Prose Reviser

## Core Workflow

1. Lock facts, sequence, outcome, chapter title, and endpoint.
2. Write `reserved later beats`; do not add them during polish.
3. Infer style in this order:

```text
User request > project style file > target/adjacent chapters
> novel_config > generic defaults
```

4. Identify scene function and the one state that must change.
5. Rewrite through action, objects, sensory anchors, dialogue pressure, and consequence.
6. Keep internal thought tied to a fresh stimulus.
7. Cut explanations the reader can infer.
8. Verify that style improvements did not alter plot ownership.

## Rewrite Contract

- Preserve factual payload and character knowledge.
- Preserve the target chapter's opening premise and ending boundary.
- Preserve delayed reveals and later chapter jobs.
- Make emotion visible through choice, body, object, silence, or cost.
- Use humor only when it grows from character and current pressure.
- Compress worldbuilding into contracts, prices, tools, injuries, records, taboos, labor, and reactions.
- Avoid copying distinctive prose from named authors or reference novels.

## Task Routing

- Read `references/prose-style-guide.md` for rewriting.
- Read `references/anti-stiffness-examples.md` for AI-tone patterns.
- Read `references/case-style-profile.md` only when project evidence or the user calls for case-derived modes.
- Read `references/scene-patterns.md` and choose only the pattern matching the current scene.
- Run `scripts/prose_metrics.py` for paragraph, dialogue, weak-term, and AI-pattern metrics.
- Use `$male-webnovel-continuity-bible` when factual or chapter-boundary risk is high.

## Immediate Checklist

Scan for:

- Abstract emotion labels without behavior.
- Generic grandeur without material evidence.
- Lore delivered as clean Q&A.
- Long exposition before the protagonist chooses.
- Consecutive sentences with identical rhythm.
- Modern jargon that conflicts with the project voice.
- Humor that flattens every character into the same speaker.
- A rewritten chapter that has a different title, core job, or endpoint.
- A scene imported from the next chapter because the current chapter felt short.

## Output

Follow the user's requested format. For `只要正文`, output only正文. For diagnosis, give concise problems followed by the rewrite.
