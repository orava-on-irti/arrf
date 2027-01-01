---
title: Records and live state
status: stands
changes: live
---

# Records and live state

A project holds two kinds of file. A record says what happened or what was said, and it is never changed afterwards. Live state says what is true now, and it is rewritten as the truth changes. The `changes` key in a file's frontmatter says which kind a file is, so a session knows what it may do to a file before it writes in it.

## The values of the key

The strictest value stands first and the loosest last.

| Value | The file is | What may be done to it |
|---|---|---|
| `frozen` | A record that is finished, f.ex. a result or a critique in its writer's words | Nothing. It is read and never written |
| `append` | A record that is still growing, f.ex. a journal or a decision record | New text is added at its end. Nothing above the end is touched |
| `rolling` | An `append` file that a cap keeps short, f.ex. a log that holds its 40 newest entries | New text is added at its end, and its oldest entries move to an archive |
| `live` | Live state, f.ex. a board's state, a design or a task list | It is rewritten in place, and each earlier version can still be read |

Version control keeps the earlier versions of a `live` file that it tracks. A `live` file outside version control needs another way of keeping them, f.ex. dated copies.

A correction to a `frozen` file is a new file that names it. A correction to an `append` or `rolling` file is a new entry, added where new entries go, that names the entry it corrects.

An `append` file that is written newest first says so with a second key, `newest: first`. New text is then added above its first entry, and nothing below is touched.

A log whose old entries are shortened as they age fits neither `append` nor `rolling`. It takes no key, and the project's own rule for it holds. The sheet says how it is kept and where the entries can still be read as they were written, f.ex. at a commit that the log names.

These rules hold for the move out of a `rolling` file.

1. The frontmatter names the archive in the key `archive`. The archive is an `append` file.
2. An entry moves whole and unchanged. It is never digested on the way.
3. The move is one commit, or one entry in the file itself, that names how many entries moved and where to.

## Where the key stands

The key stands in the frontmatter of the file it speaks of.

```
---
changes: rolling
archive: log-archive/
---
```

1. **A file with no key is `live`.** Where version control does not track such a file, only its writer changes it.
2. **A folder takes one value.** The folder's index file, f.ex. `index.md`, says it in its body and not in its frontmatter, in one line of this fixed form: `Changes in this folder: frozen`. A project that keeps no index files lists its folders and their values in its rules. This is how a file that cannot hold frontmatter, f.ex. source code or a data table, gets its value.
3. **The folder's value holds for its subfolders**, until a subfolder's own index says otherwise.
4. **A file's own key outranks its folder's.**
5. **A `frozen` folder still takes new files.** Its index file is `live`, since it lists them.
6. **A template carries the key that its copy takes.** The key speaks of the copy. The template itself is changed by the framework alone, and a project never writes in it.

A file holds one kind. A file that holds both, f.ex. a state and a log under it, is split into two files. The one exception is a quotation: the owner's words on a `live` file are a record wherever they stand. Such a quotation is kept word for word or taken out as a whole, and is never reworded or cut.

## Changing a value

A file's writer may make its value stricter at any time, f.ex. `append` to `frozen` when a month closes. A value is made looser on the owner's word alone, and the Director writes the change in its journal with the owner's words.

Only these lines may be added to a record anywhere but where new entries of an `append` or `rolling` file go.

1. The key itself, in a file that has none.
2. One line at the record's start that says it is replaced or corrected, by which file and when.

## Who keeps the key

1. **A role sets the key on every file it makes**, when it makes it.
2. **Every role reads the key before it writes in a file it did not make.**
3. **When the work first touches a record that the project already had, the Director lists the project's records**: its logs, its results, its decisions. It proposes a value for each file and folder, and the owner rules.
4. **The script `tools/check.py` holds the keys against version control** before each report. Its help text says what it names and what it cannot see.

The key is a statement and not a lock. Nothing stops a session from writing in a `frozen` file, and the check finds it afterwards. A record that was changed is put right by the session that changed it.

1. The Director finds whose change it was and why, and tells that session.
2. The session puts back the changed lines and no others, and writes a dated line beside them that says what happened. A change that the owner made is left as it is.
3. Every such change is told to the owner as a correction on the next report.

No file is put back whole from version control while it holds a line that is in no commit, since that line would be lost.
