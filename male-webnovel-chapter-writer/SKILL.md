---
name: male-webnovel-chapter-writer
description: Draft, continue, expand, rewrite, and boundary-check complete Chinese male-oriented webnovel chapters from chapter outlines, existing drafts, neighboring chapters, project style files, canon settings, summaries, beat cards, and rough plot fragments. Use when the user asks Codex to 写一章, 写第一章/新章节, 续写, 扩写, 重写现有章节, 按指定文笔成章, 根据章纲写正文, 承接上一章钩子, 保持下一章边界, 推进主线支线, 收束伏笔, preserve canon, or output platform-ready serialized chapter text.
---

# Male Webnovel Chapter Writer

## Role

Use this skill as the direct chapter-writing entrypoint. Coordinate:

- `$male-webnovel-plot-engine` for beat ownership, pressure, payoff, and hooks.
- `$male-webnovel-continuity-bible` for canon, timeline, knowledge state, and boundary checks.
- `$male-webnovel-prose-reviser` for project-specific prose rhythm and final polish.

## Mandatory Workflow

1. Identify the operation mode: `new chapter`, `continue`, `expand`, `rewrite existing`, or `polish only`.
2. Read `references/new-chapter-protocol.md`.
3. When a workspace or source folder is available, run:

```powershell
python C:\Users\Administrator\.codex\skills\male-webnovel-chapter-writer\scripts\build_chapter_packet.py <project-root> --target-chapter <N> --pretty
```

The script infers adjacent chapters, excludes backups by default, detects an existing target draft, finds the exact target-outline section, and treats the next chapter as a stop boundary.

4. Do not draft until these are known or conservatively inferred:

```text
Target chapter title and number
Exact target outline/beat
Existing target draft, if any
Previous ending pressure, except chapter 1
Next chapter reserved beats
Project style contract
Fixed canon and character knowledge
Target length
```

5. Build two lists:

```text
Allowed in this chapter:
Reserved for later chapters:
```

Do not steal a stronger beat from the next chapter to satisfy a generic checklist.

6. Lock source authority:

```text
Explicit user instruction
> exact target outline and existing target draft
> exact previous chapter
> next chapter as boundary only
> project style file and novel_config
> summaries/global outline
> general genre defaults
```

7. Build a compact scene spine:

```text
Opening pressure -> protagonist judgment -> active choice -> confrontation/test
-> visible result -> emotional consequence -> chapter-specific payoff -> ending hook
```

Add subplot, humor, or extra lore only when the target outline supports them.

8. Draft in the current project's prose style, then run continuity, boundary, style, and anti-stiffness passes.

## Existing Target Chapter

When the packet reports `existing_target_chapter_detected_read_before_rewrite`:

- Read the existing target chapter before writing.
- Treat its title, chapter role, opening premise, and endpoint as canon unless the user explicitly requests replacement.
- For a rewrite, preserve factual payload and chapter boundary while improving execution.
- Never rename chapter 1 with chapter 2's title or move chapter 2's core solution into chapter 1.

## First-Chapter Rule

Chapter 1 has no previous hook. Replace the previous-hook requirement with a premise-delivery requirement:

- Put the protagonist, immediate pressure, and personal stake on the page quickly.
- Demonstrate the protagonist's decision pattern before explaining the whole world.
- Establish the serial promise through a concrete conflict, resource, relationship, mystery, or rule.
- End at the exact boundary assigned to chapter 1.
- Do not reveal the system, inheritance, villain plan, or resource ledger early if the outline reserves it for later chapters.

## Style And Length

Choose style evidence in this order:

```text
User request > project style document > existing target/adjacent chapters
> novel_config > generic male-webnovel defaults
```

Choose length in this order:

```text
User target > existing target length > nearby chapter median > 3500-5000 Chinese characters
```

Do not force all projects into a mythic, artifact, face-slap, or system-heavy voice.

## Task Routing

- Read `references/chapter-contract.md` for input/output modes.
- Read `references/new-chapter-protocol.md` for retrieval and boundary locking.
- Read `references/style-emotion-humor.md` for style, emotion, and humor control.
- Read `references/chapter-shapes.md` for scene structure.
- Read `references/drafting-rules.md` for prose execution.
- Read `references/local-context.md` for workspace isolation.
- Run `$male-webnovel-prose-reviser/scripts/prose_metrics.py` when a draft file is available and rhythm needs verification.

## Stop Conditions

Ask one concise question only when:

- Two incompatible target outcomes remain equally supported.
- Canon conflicts require a retcon.
- The target outline is missing and no existing target chapter or usable volume beat exists.
- The user requests a specific style but supplies no interpretable style evidence.

Otherwise make conservative assumptions and continue.

## Final Self-Check

Verify:

- The title and chapter number match the exact target.
- Chapter 1 uses premise pressure; chapter 2+ answers the previous ending.
- The target outline is executed rather than replaced.
- No next-chapter reserved beat leaks forward.
- The protagonist makes a constrained choice.
- At least one state changes visibly.
- Emotion changes a choice, relationship, clue meaning, or reader expectation.
- Humor, if used, belongs to the character and does not damage stakes.
- The project style is visible in rhythm, diction, dialogue, and detail selection.
- The ending creates the intended next action without completing the next chapter.
