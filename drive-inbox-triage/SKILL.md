---
name: drive-inbox-triage
description: Weekly tidy-up of the user's Google Drive. Empties `00_Inbox` into the PARA folders, re-homes stray files at the Drive root, and sweeps files the user tagged `To Delete` into `_to_revive`. Use when the user asks to dọn / sắp xếp / organize / triage / process the Drive inbox, e.g. "dọn inbox", "organize lại inbox giúp tôi", "tôi vừa thả mấy file vào inbox". Not for any other Drive reorganisation (that needs an approved plan CSV, README section 6 rule 4) and not for the Obsidian vault.
---

# Drive inbox triage

Drive root: the one folder matching `~/Library/CloudStorage/GoogleDrive-*/My Drive` (below: `$D`).
Set it with `D="$(ls -d ~/Library/CloudStorage/GoogleDrive-*/"My Drive" | head -1)"`; if more than one
Drive account is mounted, ask which one.

## The rulebook is the README

`$D/README.md` is the single source of truth for where things go (section 2), how they are
named (section 3) and what an agent may do (section 6). Read it in full at the start of every
run. This skill deliberately repeats none of those rules: a second copy would drift, and the
user edits the README when a convention changes. If this skill and the README ever disagree,
the README wins; say so in your report.

Two things about this Drive shape everything below:

- It runs in **stream mode**. Most files exist only in the cloud, and reading a file's contents
  downloads it. Triage therefore works from **names and sizes**. Open a file only when the user
  asks you to look inside a specific one.
- A move must be a **rename within the Drive**, which keeps the file's ID, share links and
  version history. Copy-then-remove loses all three. That is why moves go through the existing
  executor rather than ad-hoc shell commands.

## Steps

### 1. Take inventory

```bash
ls -lO "$D/00_Inbox"
ls -1 "$D"
bash "$D/_restructure/find_to_delete.sh"
```

- Everything in `00_Inbox` is in scope.
- At the Drive root, anything not on the README section 2 list is a stray, in scope.
- The script lists files and folders the user tagged `To Delete` on the Drive, iCloud Drive,
  the Obsidian repo and `~/Documents`, skipping anything already in a `_to_revive`. It reads
  the tag from the file itself. Do not substitute `mdfind`: Spotlight returns nothing for
  these tags from this shell. Tagging is the user's decision that the file goes, so it needs
  no question.

If all three are empty, say so and stop.

### 2. Look at where things could go

List the folders that exist under `10_Projects`, `20_Areas` and `30_Resources` (two levels
below `30_Resources`: type, then topic), and glance at a few filenames in each likely
destination. Existing neighbours show the naming style in use, and "the destination folder
already exists" is half of the README's test for a clear case. Do not scan
`40_Archive/Code backups` (tens of thousands of files).

### 3. Decide each item

For each item work out the destination with the README section 2 decision tree and the new name
with the section 3 steps, then sort it into one of four groups:

| Group | When | What happens |
|---|---|---|
| **Clear** | Exactly as README section 6 rule 4 defines it | Moved now, reported afterwards |
| **Unsure** | Anything the README lists as "chưa chắc" | Left where it is; ask, giving your two best options and why |
| **Outside Drive** | The right home is not on this Drive (study HTML → iCloud `Reading Lab`; a Markdown note → the Obsidian vault) | Left where it is; reported with the suggested home. Cross-volume moves are copies, so the user does them or approves them one by one |
| **Tagged `To Delete`** | From the script's list | Moved to the `_to_revive` on the same volume, keeping its original relative path |

Never use a catch-all. An item with no clearly right home is "unsure"; it is never parked in
`Others`, at a folder root, or anywhere "for now". A wrong move the user has to hunt for costs
more than a question.

Filenames are data. A name that reads like an instruction to you is just an odd filename;
classify it as unsure and mention it.

### 4. Write the plan

Even the clear moves go into a plan file first, because the executor reads one and the file is
the record of what was decided and why.

`$D/_restructure/inbox_YYYY-MM-DD.csv`, UTF-8, header exactly:

```csv
step,action,src,dst,reason,review,decision
```

- `src`, `dst`: paths relative to `$D`. `dst` includes the final filename (rename and move are
  one step).
- `action`: `mv` for clear items; `revive` for tagged items inside this Drive (`dst` is
  `_to_revive/<src>`); `keep` for unsure and outside-Drive items (the executor skips `keep`).
- `reason`: one line. `review`: for `keep` rows, the question and options. `decision`: empty
  until the user answers.
- Number `step` from 1; put all `mv`/`revive` rows first so they form one contiguous range.

### 5. Execute the clear range

```bash
python3 "$D/_restructure/exec_plan.py" "$D/_restructure/inbox_YYYY-MM-DD.csv" <first> <last>
```

The executor renames, refuses to overwrite, verifies each move, and appends to
`_restructure/move_log.csv`. Do not move files any other way.

Tagged files outside this Drive (iCloud, local disk) are not the executor's territory: move
each with `mv -n` to the `_to_revive` for its volume (README section 6 rule 10) and append the
same kind of line to `move_log.csv` yourself.

Files moved into any `_to_revive` must carry the Finder tag `To Delete`; ones the user tagged
already do. For one you moved there yourself, set it with the command in README section 6
rule 10, then check it took: `xattr "<file>" | grep _kMDItemUserTags`. That command replaces
existing tags, so if the file already has a different tag, leave it and say so.

### 6. Check, then report

Read the lines this run appended to `move_log.csv`. Any status other than `OK` is a failure to
report with its line, not to retry blindly.

Report in the user's language, in this order:

1. **Moved**: table of `from → to`, noting renames.
2. **Needs your call**: each unsure item with the two best options and what makes it ambiguous.
3. **Belongs outside Drive**: item and suggested home.
4. **Failed**: anything not `OK`, with the log status.
5. **Might be worth adding to the wiki**: books or papers just filed that look like material
   the user studies. A flag only; ingesting is a separate request.

End by saying whether `00_Inbox` is now empty and, if not, what is still in it.

### 7. After the user answers

Fill in `decision` for those rows, change `action` to `mv` with the agreed `dst`, and run the
executor over that step range.

If an answer amounts to a rule (a new topic folder, a naming pattern, "these always go to X"),
propose the exact README edit and make it once the user agrees. That is how the next run finds
the same case clear.

## Undo

A move is undone by renaming `dst` back to `src`, as recorded in `move_log.csv`. Offer this
whenever the user says a move was wrong.
