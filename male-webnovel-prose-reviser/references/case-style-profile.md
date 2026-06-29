# Male Case Style Profile

Source folder:

- `I:\project\novel_edit\资料\小说案例\男频`

Analyzed `.txt` files:

- `0003003.星辰变.txt`
- `0005005.斗破苍穹.txt`
- `0009009.斗罗大陆.txt`
- `0277《将夜》（校对版全本）作者：猫腻.txt`
- `047.网游之职业人生.txt`
- `049.仙路烟尘.txt`
- `494《诛仙》作者：萧鼎.txt`

Encoding: GB18030/CP936 for text files. Use the works as technique references only. Do not copy distinctive phrasing, signature sentence patterns, or recognizable passages.

## Aggregate Rhythm

Representative sample metrics after filtering non正文 metadata:

| Metric | Value |
| --- | ---: |
| Files | 7 |
| Average paragraph | 56.1 Chinese chars |
| Median paragraph | 51 Chinese chars |
| 80th percentile paragraph | 86 Chinese chars |
| Short paragraphs <=25 chars | 26.5% |
| Medium paragraphs 26-120 chars | 66.6% |
| Long paragraphs >180 chars | 1.1% |
| Dialogue paragraphs | 43.3% |
| Average sentence | 33.5 Chinese chars |
| Median sentence | 27 Chinese chars |
| 80th percentile sentence | 53 Chinese chars |
| Questions per 10k chars | 29.48 |
| Exclamations per 10k chars | 23.22 |
| Quote marks per 10k chars | 195.81 |
| Ellipses per 10k chars | 45.04 |

Practical default:

- Most paragraphs should fall between 25-90 Chinese characters.
- Use many short paragraphs for turns: shock, answer, decision, cost, reversal.
- Keep long paragraphs rare. Use them only for controlled atmosphere, memory, tactical explanation, or mythic/historical weight.
- Dialogue can safely occupy one third to nearly half of a scene when it carries pressure, hierarchy, humor, or character relation.

## Per-Case Transferable Profiles

| Case | Transferable mechanism | Use when |
| --- | --- | --- |
| 星辰变 | Very short paragraph median, crisp action, clean upgrade pressure, direct emotional stakes | fast action, cultivation breakthrough, direct conflict |
| 斗破苍穹 | Medium paragraph flow, high dialogue/ellipsis, teasing tension, repeated pressure-release-payoff rhythm | face-slapping, alchemy/artifact trial, rivalry, youthful banter |
| 斗罗大陆 | Clear rules, team relation, training/combat readability, low exclamation density | academy/team battles, ability explanation, tactical cooperation |
| 将夜 | Restrained irony, short paragraphs, dry humor, social observation, understated emotional pressure | quiet menace, travel, political/social tension, character banter |
| 网游之职业人生 | System/rule/object detail, high dialogue and transaction logic, visible gains and mechanics | game system, inventory, profession skill, resource management |
| 仙路烟尘 | More lyrical and exclamatory, scenery-emotion fusion, classical cadence | wonder, romance-leaning atmosphere,仙侠路途, emotional reveal |
| 诛仙 | Solemn atmosphere, longer emotional sentence, moral/spiritual weight, dialogue with grief | mythic grief, sect conflict, sacrifice, tragic emotional beats |

## Style Controls

Choose one primary mode before drafting.

### Brisk Upgrade Mode

Targets:

- Median paragraph: 35-60 chars.
- Median sentence: 18-30 chars.
- Dialogue: 35-45% when interpersonal pressure matters.
- Paragraph sequence: action -> consequence -> reaction -> decision.

Use for:

- breakthrough, combat, chase, artifact activation, public challenge, slapback.

Avoid:

- long background before the protagonist acts.
- abstract power words without visible cost.

### Commercial Rivalry / Face-Slap Mode

Targets:

- Paragraphs: 45-90 chars.
- Dialogue: 40%+ if the scene relies on status and humiliation.
- Use questions, pauses, and bystander reactions, but tie each to pressure escalation.

Use for:

- antagonist provocation, public test, auction, sect hall, academy challenge, family pressure.

Method:

```text
public pressure -> protagonist apparent disadvantage -> verbal pressure -> small competence hint -> antagonist overcommit -> reversal -> visible status movement -> next threat
```

### Tactical Rule Mode

Targets:

- Sentences can be crisp and explanatory, but every rule must be tied to use.
- Use object state, cooldown, inventory, rank, cost, and visible result.

Use for:

- game systems, power systems, artifact rules, team battles, training.

Method:

```text
need -> failed use -> rule observed -> tactical adaptation -> partial success -> new limitation
```

### Restrained Irony Mode

Targets:

- Short paragraphs, dry sentence endings, less exclamation.
- Humor comes from social contrast, understatement, practical complaint, or character perception.

Use for:

- travel, politics, old-city scenes, mentor dialogue, social hierarchy, pressure before conflict.

Avoid:

- meme jokes.
- explaining why the joke is funny.

### Lyrical Mythic Mode

Targets:

- Paragraph median: 45-70 chars.
- Sentences may be longer, but concrete.
- Use sensory and ritual detail: inscription, dust, rust, bell tone, cloth, wound, weather, old names.

Use for:

- historical memory,神器 awakening, sect tragedy, sacrifice, family debt, civilization inheritance.

Avoid:

- vague grandeur: "古老而巨大", "难以想象", "仿佛来自远古".
- excessive scenery without action pressure.

## Emotion And Humor From Cases

Emotion works best when it changes behavior:

- a protective choice
- a missed line
- a familiar object in a new context
- a public victory that privately hurts
- a cost placed on the body
- a past debt repeated under new pressure

Humor works best as pressure release:

- banter before danger resumes
- practical reaction to supernatural absurdity
- dry understatement after an exaggerated event
- status contrast in public scenes
- character-specific complaint

Keep humor sparse. Do not let all characters share the same comic voice.

## Anti-Patterns

Avoid these when using the case profile:

- Copying author-specific phrasing.
- Turning all male-frequency prose into one style; the cases range from crisp upgrade to solemn lyrical.
- Replacing scene movement with "文笔好看".
- Treating dialogue as filler. In the cases, dialogue often carries status, suspicion, humor, and power relation.
- Overusing ellipses to fake hesitation. Use action or withheld information when possible.

## Mode Selection By Current Project

Do not carry a style target from one project into another.

Choose from current evidence:

- Farming, family management, experiments, contracts, or commerce: `Tactical Rule Mode + Restrained Irony Mode`.
- Public provocation or status reversal: `Commercial Rivalry / Face-Slap Mode`.
- Combat, breakthrough, chase, or urgent rescue: `Brisk Upgrade Mode`.
- Relic, ritual, history, sacrifice, or mythic memory: `Lyrical Mythic Mode`.

Use one primary mode and at most one supporting mode. A project-local style document overrides this reference.
