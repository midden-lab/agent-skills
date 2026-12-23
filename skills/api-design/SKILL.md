---
name: api-design
description: Design or change an interface that other code depends on, so it's hard to misuse and doesn't break its callers. Use when adding or changing an HTTP endpoint, webhook, shared module, library function, command-line tool or the data passed between a frontend and backend, or when reviewing an API.
---

# API Design

An interface is a promise. Once something depends on it, changing it costs far more than designing it did.

## 1. Know the callers

List who calls it now, or will: web, mobile, scripts, other services, people outside the project. Can you update them all at the same moment as the server? Installed apps, cached pages and outside users keep calling the old version.

Then read two or three similar interfaces in the same project. **Follow their naming, errors and paging, even if you'd have chosen differently.** One consistent style beats a better one used once.

## 2. Write the contract first

Before the code, show:

- the inputs, with types, limits and what's optional
- **where the caller gets each input.** If it needs an ID, find the call that gives that ID to this caller. If none does, the interface can't be used.
- the output, with an example
- each error, and what the caller should do about it
- who may call it, and what they can see
- what a second identical call does, including deleting something already gone

Get the user's agreement if anything outside this repository will depend on it.

## 3. Check the design

- **Errors:** one shape everywhere, with a message for people and a fixed code that programs can test. If the project's errors have no code, follow the project, and suggest adding one everywhere instead of only here. Don't reveal internals: on a test copy, try a duplicate, an unknown ID and a bad value, and read what comes back. An unknown address must fail, not return the home page with a 200.
- **Input:** check it once, where it enters, and refuse what you don't understand instead of guessing. Treat replies from other services as untrusted too.
- **Output:** return only what callers need. Anything visible, including order and wording, will be relied on. List fields by name, so a new database column doesn't become public by accident.
- **Lists:** set a maximum size and a fixed order, unless the list can't grow. If rows are added while people page through, continue from the last item, because page numbers repeat or skip rows.
- **Misuse:** make wrong calls impossible where you can. Two true/false arguments in a row will get swapped, so name them.

## 4. Make repeats safe

Networks fail after the work is done but before the reply arrives, so callers retry. For anything that charges, sends or creates:

- The caller makes one key for each intended action and reuses it for every retry.
- Save the key **before** doing the work, under a unique constraint that includes the caller, so nobody gets someone else's result. Looking first and saving afterwards lets two requests through.
- Save the request, or a hash of it, with the key, and add the result when it's done.
- Same key and same request: return the first result. Same key and a different request: refuse it.
- Still running: say so. Don't start a second one.
- A timeout or a crash halfway means "unknown", not "failed". Find out what happened before trying again. Never let a stuck key expire into a retry, because that repeats the action.
- Keep keys for longer than anything could retry.

If you don't support this, say in the contract that repeating the call isn't safe.

## 5. Change it without breaking callers

Usually safe: a new endpoint, a new optional input, a new output field. Check first that callers ignore fields they don't know.

Breaking: removing or renaming anything, changing a type or meaning, a new required input, stricter limits, a different default or order. A new value in a fixed list can break callers that handle only the old ones.

For a breaking change, add the new form beside the old one, move the callers, then follow the `migrate` skill to retire the old one. Avoid keeping two versions for good.

## 6. Prove it

For a plan with no code yet, walk each caller through it from start to finish, using only what earlier calls gave them. Check it against the existing routes too, because one can hide another.

Test the contract from the caller's side: a good call, each error, someone without permission, too much data and a repeated call. If the project generates its types or schema, regenerate and compare them.
