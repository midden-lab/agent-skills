---
name: observability
description: Make it possible to tell whether a running system works, and why when it doesn't. Use when adding or reviewing logs, metrics, health checks, error reporting or alerts, when a feature adds a background job or calls another service, when nobody would notice a failure, or when a production problem couldn't be explained from the data available.
---

# Observability

For a failure happening now, use `debug`. This skill makes the next one easy to notice and explain.

## 1. Start with questions

Write two to four questions someone will ask when this breaks, such as "Did last night's import run?" or "Why was this person refused?". For any running service, include:

- Is it up, as seen by a user?
- Which version is running?
- Did each scheduled job run, and finish?
- Who finds out when something fails, and how?

Then check what answers each one today, by looking at real output. Say which environment it came from: a stopped development copy isn't an outage. Every signal you add must answer a question.

## 2. Use the smallest signal that answers it

| Question | Signal |
|---|---|
| Is it up? | a check from outside the server |
| What happened in this case? | a log line |
| How often, or how slow? | a count or a timing |
| Where did the time go, across services? | a trace |
| Did the job run? | a "last succeeded at" time that something checks |

Use what the project already has. A small site may need only an outside check, error reporting and good logs. Ask before adding a service that costs money or receives data.

## 3. Write logs that can be searched

- Give each event a fixed name and separate fields: `event: 'import_failed', source, attempt`. Don't build sentences from values.
- Give each request or job run an ID, and put it on every line it writes and every call it makes. If several things can start the same job, record which one did.
- `error` means someone may need to act. `warn` means it went wrong but was handled. `info` is a notable event.
- Log a failure once, where it's handled, with its cause. Never swallow one silently.
- **Choose which fields to log.** Never log secrets, whole requests or responses, or personal data the project has promised not to keep. Check for such a promise before turning on automatic request logging.

For metrics, use labels with few possible values, such as the route pattern or the status group. Never use IDs, full addresses or error text. Look at the slowest 5%, not the average.

## 4. Alert only when someone should act

- Alert on what people feel: the site is down, requests fail, a job is overdue. High CPU alone isn't an alert.
- **Watch for silence.** A job that never starts logs no error, so alert when its last success is too old.
- The alert must not depend on the thing it watches. A server can't report that it's off.
- Say what it means, what to check first and how to fix it, in the alert or a short runbook.
- If an alert is usually ignored, fix it or delete it.

## 5. Prove it

Cause each failure on a test copy, then answer your questions using only the signals. **First block or fake every outgoing call,** because a test copy can still reach real services. If you may only look, trace each failure through the code instead, and say it wasn't tested. Then allow only the alert channel, send each alert once, and confirm it reaches a person. Read the real log output and check for secrets.

Report each question, what answers it now, and what still can't be answered.
