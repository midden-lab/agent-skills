# Agent Skills

**A small set of Claude Code skills for spec-driven development: agree what to build, write it down, build it in small steps, and prove each one.**

Coding agents tend to take the shortest path. They guess at unclear requests, skip the plan, and call work finished without checking it. These skills slow down the few moments where a mistake is expensive, and stay out of the way otherwise.

```
   DEFINE            PLAN             BUILD            PROVE            LAUNCH
 ┌─────────┐     ┌───────────┐    ┌───────────┐    ┌───────────┐    ┌───────────┐
 │  Agree  │ ──▶ │   Write   │ ─▶ │ One step  │ ─▶ │ Evidence, │ ─▶ │ Go or     │
 │ on what │     │  the spec │    │ at a time │    │  review   │    │ no-go     │
 └─────────┘     └───────────┘    └───────────┘    └───────────┘    └───────────┘
   define        plan-architect   plan-executor    change-review       launch
                 api-design       test-first         skeptic           observability
                 security         debug              security
                 migrate          docs               performance
                 plan-review                         QUALITY.md
```

## How this is spec-driven

The spec comes before the code, and the code is checked against it. Here the spec is one short plan file in the project's `plans/` folder, not a separate requirements document.

| Part of the spec | Where it's written | How it's used |
|---|---|---|
| What will be different, and for whom | **Goal** | agreed with you before any planning |
| How we'll know it worked | **Success** | checked before the plan is marked complete |
| What we're not building | **Out of scope** | keeps the work from growing |
| What each step must do | **Acceptance criteria** | ticked only with evidence, such as a passing test |
| Where a person must decide | **Requires review** | work stops there every time |
| The standard for every change | `QUALITY.md` | written once per project, so plans don't repeat it |

If the plan and the code disagree, work stops and you decide. The agent doesn't quietly change the plan to match what it built.

A change that fits in one step doesn't need a plan. Every skill except `plan-executor` and `plan-tldr` also works without one.

## Using them

Type `/` and the skill's name, or describe the work and let Claude choose. Naming the skill is more reliable.

| What you're doing | Skill | Main idea |
|---|---|---|
| Deciding what to build | `/define` | One question at a time, until you agree |
| Planning it | `/plan-architect` | Short plans, with the riskiest part first |
| Building it | `/plan-executor` | One step at a time, each one proved |
| Checking progress | `/plan-tldr` | Every unfinished plan on one screen |
| Checking a plan for gaps | `/plan-review` | Someone other than the author checks it against the code |
| Checking a code change | `/change-review` | Try to break the code and its tests |
| Checking a decision or a claim | `/skeptic` | Assume it's wrong and look for where |
| Going live | `/launch` | A green pipeline isn't proof |

### An example

1. **`/define` let people share a saved place with a friend.** Claude asks who it's for and what happens when a friendship ends, then restates the goal and waits for your yes.
2. **`/plan-architect`** writes a numbered plan, such as `plans/012-share-places.md`. It calls on `security` for the permissions and `migrate` for the new table, and marks those steps for review. The plan opens beside Claude, and isn't committed until you've reviewed it.
3. **`/plan-review`** runs by itself before you see the plan. A fresh reviewer checks it against the code. Claude corrects wrong facts, tells you what it changed, and leaves the real choices to you.
4. **`/plan-executor`** builds step 1 with a failing test first, runs `/change-review` on the result, records the evidence, and asks before going on. At a review step it stops for you, and shows you the code changes in a popup before anything is committed.
5. **`/launch`** checks the exact code going live and how to undo it. After the deploy, it checks that sharing really works.

## The skills

### Define

| Skill | What it does | Use it when |
|---|---|---|
| [define](skills/define/SKILL.md) | Agrees the outcome, limits and what's out of scope | A request leaves the important parts open |
| [quality-bar](skills/quality-bar/SKILL.md)* | Writes a project's `QUALITY.md` from checks that really run | A project has no written standard |

### Plan

| Skill | What it does | Use it when |
|---|---|---|
| [plan-architect](skills/plan-architect/SKILL.md) | Writes the plan and brings in specialist skills | The work needs more than one step |
| [plan-review](skills/plan-review/SKILL.md) | Finds what a plan gets wrong or leaves out, before you read it | A plan is written or has changed a lot |
| [api-design](skills/api-design/SKILL.md) | Designs an interface that's hard to misuse and doesn't break its callers | Other code will depend on it |
| [migrate](skills/migrate/SKILL.md) | Changes stored data or retires something without breaking the running version | A column, table, endpoint or service changes or goes away |
| [plan-tldr](skills/plan-tldr/SKILL.md) | Shows unfinished plans and what's left | You want to know where things stand |

### Build

| Skill | What it does | Use it when |
|---|---|---|
| [plan-executor](skills/plan-executor/SKILL.md) | Builds one step at a time, proves it and records it | A plan is ready |
| [test-first](skills/test-first/SKILL.md) | Writes a failing test before the code | Behavior changes |
| [debug](skills/debug/SKILL.md) | Finds the cause before fixing anything | Something fails or stops working |
| [docs](skills/docs/SKILL.md) | Records decisions, and checks docs against the code | A choice is expensive to reverse, or docs may be wrong |

### Prove

| Skill | What it does | Use it when |
|---|---|---|
| [change-review](skills/change-review/SKILL.md) | Checks a change against what was asked, and breaks it on purpose to test its tests | Code is finished but not committed, or a dependency is updated |
| [skeptic](skills/skeptic/SKILL.md) | Tries to prove a plan, change or report wrong | You're about to rely on it, or it's hard to undo |
| [security](skills/security/SKILL.md) | Finds how a design or code could be attacked | It involves sign-in, permissions, uploads, secrets or personal data |
| [performance](skills/performance/SKILL.md) | Measures, changes one thing, and keeps only what helps | Something is slow, or has a speed target |

### Launch

| Skill | What it does | Use it when |
|---|---|---|
| [launch](skills/launch/SKILL.md) | Gives a go or no-go, plans the way back, then checks the live result | Something is about to deploy, or just did |
| [observability](skills/observability/SKILL.md) | Makes failures easy to notice and explain | Nobody would know if it broke |

### Learning, separate from the flow

| Skill | What it does | Use it when |
|---|---|---|
| [code-mentor](skills/code-mentor/SKILL.md)* | Teaches while you write all the code | You want to learn by building |
| [learning-path-creator](skills/learning-path-creator/SKILL.md)* | Builds a researched study plan | You want to study a topic |

\* Runs only when you call it by name.

## How they fit together

`plan-architect` and `plan-executor` coordinate. The others do one job each, and are called when that job comes up:

```
define ──▶ plan-architect ──▶ plan-executor ──▶ launch
                │                  │                  │
                ├─ api-design      ├─ test-first      ├─ migrate
                ├─ security        ├─ debug           └─ observability
                ├─ migrate         ├─ docs
                ├─ observability   ├─ change-review (every code step)
                ├─ performance     └─ QUALITY.md (from quality-bar)
                ├─ docs (decisions)
                └─ plan-review (every plan)
```

Something becomes its own skill when only some plans need it and it's useful without a plan. That keeps the two coordinators short.

## What the skills have in common

- **Evidence, not confidence.** "Should work" doesn't count. A test, a command's output or a look at the result does.
- **You make the decisions that are hard to undo.** Approval to keep going never covers a review step or a deploy.
- **Short on purpose.** A rule stays only if it changes what Claude does. Details that few tasks need are in `references/` and load only when needed.
- **The project's own rules win.** If a repository has its own plan conventions or release runbook, the skills follow it.

## Requirements

| What | Why |
|---|---|
| [Claude Code](https://code.claude.com/docs) | runs the skills; they haven't been tried with other agents |
| Python 3 | runs `plan-tldr` |

### Optional

| What | Why |
|---|---|
| [herdr](https://herdr.dev) 0.8.0 or later | a terminal workspace for running Claude Code |
| [herdr-annotate](https://github.com/plannotator/herdr-annotate), full version (not Lite, which can't show plans or diffs) | shows plans in a split and code changes in a popup, and sends your comments back to Claude |

Without them, `plan-architect` gives you the plan's path and `plan-executor` points you to the diff instead.

### Set up herdr-annotate

Install the version that was reviewed for this repository:

```bash
herdr plugin install plannotator/herdr-annotate --ref fc658b97dba44a19057b00a9dd2d10a9147e6522
```

The install downloads two ready-made programs that run with your account's access, so read the changes before moving to a newer version.

The skills open these by themselves:

| What | Where | Why | Opened by |
|---|---|---|---|
| Plans | a split on the right | you can discuss the plan while you read it | `plan-architect` |
| Code changes | a popup | there's more width, and you review before committing | `plan-executor` |

To open them yourself with `Ctrl+B`, `D` and `Ctrl+B`, `Shift+V`, add this to `~/.config/herdr/config.toml`:

```toml
[[keys.command]]
key = "prefix+d"
type = "plugin_action"
command = "annotate.open"
description = "review plans and documents in this folder"

[[keys.command]]
key = "prefix+shift+v"
type = "shell"
description = "review uncommitted code changes in a popup"
command = """
REPO=$(git -C "${HERDR_ACTIVE_PANE_CWD:-$PWD}" rev-parse --show-toplevel) || {
  "$HERDR_BIN_PATH" notification show "No git repository in this pane"; exit 1; }
"$HERDR_BIN_PATH" plugin pane open --plugin annotate --entrypoint doc --placement popup \\
  --width 90% --height 85% --focus --cwd "$REPO" \\
  --env PLANNOTATOR_TUI_REVIEW=uncommitted --env PLANNOTATOR_TUI_REPO="$REPO" \\
  --env PLANNOTATOR_TUI_DELIVER_TO="$HERDR_ACTIVE_PANE_ID"
"""
```

and this, which sets where plans open, to `~/.config/plannotator-tui/config.toml`:

```toml
[herdr]
placement = "split"
split_direction = "right"
```

Then run `herdr config check` and `herdr server reload-config`.

In either view, select text or lines and press `c` to comment, `E` to send your comments to Claude, and `q` to close. Comments are kept as plain text in `~/.plannotator`. To stop it also keeping a history of what you send, put `{"feedbackHistory": false}` in `~/.plannotator/config.json`.

## Install

```bash
git clone git@github.com:midden-lab/agent-skills.git
cd agent-skills
mkdir -p ~/.claude/skills
for s in "$PWD"/skills/*; do
  t=~/.claude/skills/$(basename "$s")
  if [ -e "$t" ] || [ -L "$t" ]; then echo "skipped, already there: $t"; else ln -s "$s" "$t"; fi
done
```

The skills are linked, not copied, so an edit here takes effect in every project straight away. To remove one, delete its link in `~/.claude/skills/`.

## What's in the repository

| Path | Contents |
|---|---|
| `skills/<name>/SKILL.md` | the skill: when to use it, then the steps |
| `skills/<name>/references/` | detail that loads only when needed |
| `skills/plan-tldr/scripts/` | the script that reads plan files |
| [ADOPTING.md](ADOPTING.md) | how to fold in someone else's skill, and lessons so far |

## Status

This set is new. Earlier versions of `security` and `launch` were each tried once on real code or a live site. `skeptic` has been used twice on real plans, the second time with three separate reviewers. `plan-review` and `change-review` were tested on earlier work whose problems we already knew, then used on real plans and code by a session that didn't write them, and corrected from its feedback; the results are in [ADOPTING.md](ADOPTING.md). `api-design`, `docs`, `observability` and `performance` were each followed once, for review only, by a session that didn't write them, and corrected from its feedback. In `migrate`, the rules marked **Tested** were run on throwaway databases; check the rest before relying on them. Most skills were edited after their trial, and the current text hasn't been rerun. The others haven't been used on real work yet, and neither has the whole flow from start to finish. Whether each skill starts by itself at the right moment hasn't been tested, so call them by name when it matters.

## Changing a skill

Keep it specific, checkable and short. Try it on real work, run `/skeptic` on it, and fix what goes wrong. To bring in an outside skill, follow [ADOPTING.md](ADOPTING.md).

## Credits

`define`, `test-first`, `debug`, `security`, `migrate`, `skeptic`, `change-review`, `launch`, `api-design`, `docs`, `observability`, `performance`, `quality-bar` and parts of `plan-architect` and `plan-executor` adapt ideas from [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT, © 2025 Addy Osmani). This README follows the shape of that project's. The upstream license is in [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES).

## License

MIT; see [LICENSE](LICENSE).
