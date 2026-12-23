---
name: security
description: Find how a feature or change could be attacked, and what must stop it. Use when designing or reviewing anything that involves login, permissions, untrusted input, uploads, secrets, personal data, server-side fetches, file deletion, new dependencies or an LLM, or when asked for a security review, audit or threat model of a design, file, feature or whole repository.
---

# Security

Work from how it could be attacked, not from a list of controls. Use **Design** before code exists, and **Review** once it does.

## Map it first

Both start here. Keep it to a few lines.

1. **Entry points.** Where does data arrive that someone else wrote? Count requests, uploads, webhooks, other services' responses, queues, fetched pages and model output. Count local values too: a path or name written by another process is only as trustworthy as whoever wrote it.
2. **What's worth attacking.** Credentials, personal data, money, admin actions, other users' records, the ability to delete.
3. **Abuse cases.** At each entry point ask whether someone could: pretend to be another user or service, change data they shouldn't, deny having done it, read what isn't theirs, exhaust it, or gain more rights.

Then open only the sections of [references/controls.md](references/controls.md) that match what you found.

## Design

Turn each realistic abuse case into something the work must satisfy:

- a trap to avoid
- a criterion that proves the attack fails: "User B gets 404 for user A's file", not "access is secure"
- a review flag on the step

In a plan, these go in that step's `Avoid`, `Acceptance criteria` and `Requires review` lines. Don't write a separate threat document unless asked.

Ask the user before choosing any of these: a new login or permission model, a new kind of personal data, a new outside service that receives data, or wider access for anyone.

## Review

1. **Set the scope:** a diff, a feature or the whole repository. For a diff, also read the code around it. The missing check is often in a file that didn't change.
2. **Trace each entry point** to where its data is used: a query, shell, page, file path, outgoing request, permission decision or log. Note what checks it on the way.
3. **Look for what's missing.** Compare similar routes. If four check ownership and the fifth doesn't, that's a finding.
4. **Try to disprove each finding.** Look for a check elsewhere, a framework default, or a reason the path can't be reached. Drop what you disprove. Mark what you can't settle as unconfirmed, and say what would settle it.

Test an attack only against a local or test copy, with made-up data and outgoing calls blocked or faked. Never print a secret's value: give its file, line and kind.

| Severity | Meaning |
|---|---|
| Critical | anyone can exploit it, with serious damage: fix before anything else |
| High | exploitable under realistic conditions: fix before release |
| Medium | limited damage, or needs unusual access: schedule it |
| Low | extra protection, no known attack |

Report the worst first. Give each finding a severity, `file:line`, the attack in one or two sentences (who does what, and what they get), the fix, and the test that would prove it. End with what you didn't check. If you found nothing, say so and don't pad the list.

Don't fix anything unless asked. Never suggest turning a protection off as a fix.

For pending changes on a branch, Claude Code's `/security-review` is a useful second opinion. This skill also covers designs, existing code and whole repositories.
