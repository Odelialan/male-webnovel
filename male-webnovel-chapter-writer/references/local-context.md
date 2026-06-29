# Local Context

## Workspace Isolation

Use the current user-supplied project root as the primary context boundary.

Prefer these project-local sources when present:

```text
novel_config.json
outlines/
chapters/
summaries/
characters/
worldbuilding/
ideas/
```

Do not automatically read:

```text
.autosave_backups/
.versions/
deleted/
unrelated sibling novel projects
global case libraries
old project drafts referenced by another skill
```

Read backups only when the user asks to recover, compare, or inspect versions.

## Context Packet

Run:

```powershell
python C:\Users\Administrator\.codex\skills\male-webnovel-chapter-writer\scripts\build_chapter_packet.py <project-root> --target-chapter 12 --pretty
```

The script:

- scans before ranking instead of stopping at the first files found,
- excludes backup/version directories by default,
- matches chapter numbers exactly so chapter 1 does not match chapters 11 or 15,
- infers previous and next chapters,
- extracts the relevant target-outline section,
- detects an existing target draft,
- returns the next chapter as a boundary reference.

Use `--include-backups` only for deliberate recovery work.

## Source Discipline

Use external case novels or writing tutorials only when the user explicitly asks for them or the project style file points to them. Extract high-level craft traits; do not import plot facts, characters, imagery, or project-specific defaults.
