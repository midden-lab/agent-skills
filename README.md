# claude-skills

Personal Claude Code skills used across all projects. Each folder in `skills/` is linked into `~/.claude/skills/`, so an edit here takes effect everywhere.

## How they fit together

    define -> plan-architect -> plan-executor -> plan-tldr (progress)
                      |           |-> test-first, debug (also work without a plan)
                      |-----------|-> security (design in plans, review of steps, or alone)
                      |-----------|-> skeptic (try to prove it wrong, also alone)
                      |-> migrate (data changes and retiring things, also alone)
                                  |-> QUALITY.md, written by quality-bar
                                  |-> launch (go or no-go, then proof it worked)

| Skill | Job | Starts |
|---|---|---|
| `define` | agree what to build and what's out of scope | automatically or by name |
| `plan-architect` | write a short plan | automatically or by name |
| `plan-executor` | build one step at a time and prove it | automatically or by name |
| `plan-tldr` | show unfinished plans | automatically or by name |
| `test-first` | failing test before code | automatically or by name |
| `debug` | find the cause before fixing | automatically or by name |
| `security` | find how a design or code could be attacked | automatically or by name |
| `migrate` | change stored data or retire something safely | automatically or by name |
| `skeptic` | try to prove a plan, change or claim wrong | automatically or by name |
| `launch` | decide if a release is ready, and prove it worked | automatically or by name |
| `quality-bar` | write a repository's `QUALITY.md` | by name only |
| `code-mentor` | teach while you write the code | by name only |
| `learning-path-creator` | build a study curriculum | by name only |

## Install

To link a skill on a new machine, from the repository root:

    ln -s "$PWD/skills/<name>" ~/.claude/skills/<name>

Before folding in someone else's skill, follow [ADOPTING.md](ADOPTING.md).

## Credits

`define`, `test-first`, `debug`, `security`, `migrate`, `skeptic`, `launch`, `quality-bar` and parts of `plan-architect` and `plan-executor` adapt ideas from [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT, © 2025 Addy Osmani).
