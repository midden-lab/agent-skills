---
name: launch
description: Decide whether a release is ready to go live, and prove it worked afterwards. Use before deploying, promoting or merging something that deploys, when asked "are we ready to ship?", for a go/no-go or a rollback plan, before a first public launch, or after a deploy to check that production is healthy.
---

# Launch

A green pipeline says the deploy ran. It doesn't say the right version is running, that the data survived, or that people can use it.

**Going live needs the user's word.** "Check whether we're ready" isn't a go-ahead. "Merge it if everything passes" is, for exactly those checks: if one fails or can't be run, stop and ask.

For a small change that is easy to undo, or a staging deploy, keep it short: check the exact code, know the way back, then confirm that the right version is running and the main things work.

If the repository has a release runbook, follow it, and use this to find what it misses.

## 1. Know what this release does

- **What triggers it.** Merging may be the deploy. Read the workflow.
- **What is in it.** List every change since the version now running, not just the latest one.
- **What it can't take back:** data changes, emails, removed features, long-lived browser headers. For data changes, follow the `migrate` skill.

## 2. Check that it's ready

Each check needs evidence from the exact code that will go live. A pass on another commit counts only if the files are identical (`git diff <tested> <going live>` is empty). A check that was skipped or never ran is not a pass. Neither is a green pull request that has fallen behind its target branch: update it and let the checks run again. When checks are skipped for some changes, such as docs, a quick commit can carry an earlier one live before that one's checks finish, so check every commit since the running version.

- Tests, build and review are done, including the slow tests that only run at this stage.
- New settings and secrets exist in the target environment. Check their names and never print their values.
- A backup finished recently, there is a copy off the server, and a restore has been tried.
- Someone would find out if it broke. Say how: an alert, or a person who will look. If nothing would, report the gap and offer the `observability` skill.

## 3. Plan the way back

Write down before the deploy:

- **The command** that restores the previous version, and proof that version is still available.
- **What it doesn't restore.** Going back usually returns the code, not the data. Would the old version work with what the new one has written?
- **What would trigger it.** Use numbers if there is enough traffic to compare. On a small site use plain failures: a page won't load, sign-in fails, a count drops.

Stage the release or put it behind a flag only if there are enough users to learn from, or if turning it off must be faster than redeploying.

## 4. Decide

Give one verdict, then the evidence:

- **Go**
- **Go once** these named things are done
- **No-go:** what fails, and the shortest way to a go

A deadline doesn't turn a failed check into a pass. The user may accept a risk: name it and record it.

Save a "before" record of whatever must not change: row counts, file counts, key pages.

## 5. Prove it worked

After the deploy, from outside the server where possible:

1. **The right version is running.** Compare the running commit or image digest with the one you meant to ship.
2. **The data matches** the "before" record.
3. **The main things people do work.** Try each one, especially what the health check doesn't cover, such as media, sign-in and background jobs. Look at the content, not just the status: many sites answer 200 with the home page for an address that doesn't exist. Use a test account, and don't change real data.
4. **New settings took effect** in the running system, not just in the repository.
5. **Logs show no new errors.** Look again after real use, and after the next scheduled job.

If something fails that you agreed would trigger a rollback, recommend it at once and find the cause afterwards. Then check the restored version the same way.

Report what is live, what you checked, what you couldn't check and what to watch. Add anything the runbook missed to it.

## First public launch

Also check: domain and certificate renewal, sign-up and password reset emails arriving, limits on sign-in and on anything that costs money, error pages, a privacy page if you collect personal data, keyboard and phone use, and who gets told when it breaks. Run the `security` skill if nobody has.
