# Controls

Open the section you need. Each gives the rule, then the mistake that makes it look done when it isn't. Use the framework's own feature where it has one, and check its current documentation.

## Contents

[Access](#access) · [Login and sessions](#login-and-sessions) · [Input and output](#input-and-output) · [Uploads](#uploads) · [Outgoing requests](#outgoing-requests) · [Deleting and moving files](#deleting-and-moving-files) · [Rate limits](#rate-limits) · [Browser protections](#browser-protections) · [Errors and logs](#errors-and-logs) · [Secrets](#secrets) · [Dependencies](#dependencies) · [Personal data](#personal-data) · [LLM features](#llm-features)

## Access

- Check on every request that this user may act on this record. Being logged in isn't enough.
- Put the check on the server, as close to the data as you can, so a new route can't forget it.
- Accept only the fields a user may change. **Mistake:** passing the whole request body to an update, which lets the caller set `ownerId` or `role`.
- Cover the side doors: lists, search, exports, file downloads, background jobs.

## Login and sessions

- Hash passwords with argon2, scrypt or bcrypt (cost 12 or more).
- Session cookies: `HttpOnly`, `Secure`, `SameSite=Lax` or `Strict`, with an expiry. `SameSite=None` needs separate protection against cross-site requests.
- Issue a new session at login. End sessions at logout and password change.
- Reset links: single use, an hour at most, and the same reply whether or not the account exists.
- For signed tokens, check the signature, algorithm, expiry, issuer and audience.

## Input and output

- Check shape, length, range and allowed values where data enters. Use only the checked result afterwards.
- Use query parameters, and argument lists instead of shell strings. **Mistake:** parameterizing values but building a table, column or sort name from input. Use a list of allowed names.
- Let the framework escape output. If raw HTML is unavoidable, clean it with a maintained sanitizer.
- Redirect only to known destinations.
- Never deserialize untrusted data with a format that can run code.

## Uploads

- Cap the size while reading, not after. Allow only the types you need and check the content. The extension and the declared type prove nothing.
- Choose the stored name yourself. Never build a path from the uploaded name.
- Serve uploads so that they can't run as a page: a correct content type, `nosniff`, and a download header or a separate origin for risky types.
- Image, audio and archive parsers are attack surface. Keep them updated, and limit dimensions, unpacked size and time.

## Outgoing requests

Applies whenever a user influences a URL the server fetches: webhooks, imports, previews, image proxies.

- Allow only the schemes and hosts you need, and refuse redirects or check each one.
- If any host is allowed, resolve every address and refuse private, loopback, link-local and reserved ranges, for IPv4 and IPv6. Cloud metadata at `169.254.169.254` is the usual target.
- **Mistake:** checking the address and then fetching by name. The name can resolve differently the second time. Connect to the address you checked, keeping the original name for TLS, or send traffic through a filtering proxy.
- Set a timeout and a response size limit.

## Deleting and moving files

A delete is only as safe as whoever wrote the value naming its target. "It looks like a valid path" isn't permission. Before the call, all three must hold:

1. The target, with symlinks resolved, is inside an allowed root. Resolve the root as well.
2. It is at least one level below that root, so the root itself is never the target.
3. There is evidence that it belongs to this operation, read before anything is removed.

If any fails, log it and stop. Never fall back to a broader path.

**Mistake:** treating a marker file inside the folder as proof. Anyone who can write there can write the marker. And if another process can swap a folder between the check and the delete, work from an open handle that doesn't follow links.

## Rate limits

- Limit login, reset and signup strictly (about 10 tries per 15 minutes), expensive work by cost, and the rest generally.
- **Mistake:** counting in memory with several processes. The limit multiplies, or on serverless never triggers. Use a shared store.
- **Mistake:** counting the proxy's address, so everyone shares one limit. The opposite is trusting any `X-Forwarded-For`, which lets callers invent one. Trust exactly the proxies you run.
- **Mistake:** limiting single IPv6 addresses. One home connection usually has a whole /64 of them, so count by that prefix.

## Browser protections

- Start the content security policy at `default-src 'self'` and open only what is needed.
- Send `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, a referrer policy, and `frame-ancestors` to stop framing.
- Allow cross-origin requests only from a fixed list. **Mistake:** echoing back any origin while allowing credentials.

## Errors and logs

- When a check errors, refuse. **Mistake:** a `catch` that lets the request through.
- Show users a general message. Keep stack traces, queries and paths in server logs.
- Log logins, permission refusals and admin actions with who and when. Never log passwords, tokens or whole request bodies.

## Secrets

- Load them from the environment or a secret store, and stop at startup if one is missing. Commit only placeholders.
- Keep them out of client bundles, image layers, build output and command lines.
- **A secret that reached a remote is compromised.** Replace it first, then clean the history.
- To check staged changes without printing values: `git diff --cached -i -G'password|secret|api_key|token' --name-only`

## Dependencies

- One lockfile per project, and CI installs exactly what it says.
- Run the package manager's own audit. Judge each finding by whether the vulnerable code can be reached. Record what you defer, why, and when to look again.
- Don't apply forced fixes automatically. They can cross major versions.
- An audit finds only known problems. For a new package, check the exact name, owner, age, activity and what it pulls in.
- Install scripts run code on your machine. Block them by default, read them, and allow only those needed. How to do this changes between package manager versions, so check the current documentation.

## Personal data

- Collect it only for a stated purpose. Data you don't hold can't leak.
- Decide how long to keep it, and make deletion work everywhere: backups, caches, search indexes, analytics. **Mistake:** a "delete account" that only sets a flag.
- Sending it to an analytics, email or LLM provider is sharing it. That is the user's decision, and may need consent or an agreement.

## LLM features

- **Treat model output as untrusted input.** Check it against a schema before it reaches a query, shell, page, path or tool.
- **Assume any text the model reads can carry instructions,** including documents, web pages and search results. The system prompt isn't a security boundary. Enforce permissions in code, as the current user.
- Give tools the narrowest rights that work, check every argument, and require confirmation for anything destructive or sent outside.
- For retrieval, filter by who may see each document before it reaches the model, not after. Check who can add documents.
- Keep secrets and other users' data out of the context, and assume the system prompt will leak.
- **Mistake:** rendering model output with images or links to any host, which can carry data out in the URL.
- Cap tokens, requests, loops and spend per user.
