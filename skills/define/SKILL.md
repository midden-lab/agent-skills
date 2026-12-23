---
name: define
description: Agree what to build, and what not to build, before any plan or code. Use when a request leaves open who it is for, why it matters, what success looks like or what is out of scope, or when the user says "interview me", "is this the right thing to build?", "help me think this idea through" or wants to compare ideas first. Not for small, clear requests.
---

# Define

Reach a short statement of intent that the user has confirmed. Write no plan and no code here.

## 1. Start with a guess

Read the relevant code and docs first, so you never ask what you could look up. Then say in one sentence what you think the user wants, and what you're still unsure of.

## 2. Ask one question at a time

Attach your best guess and the reason for it, because reacting is easier than answering from nothing. Use `AskUserQuestion` when the answers are concrete options, with your guess first. Otherwise ask in plain text. Let each answer shape the next question.

Ask about what would change the work most:

- Who is it for, and what do they do today?
- What will be different when it works? Turn "faster" or "cleaner" into something you can check.
- What limits it: time, cost, existing data, things that must not change?
- What are we deliberately not doing?

Stop when you can predict the user's next answers. If several rounds haven't made it clearer, say so and suggest stepping back.

**When an answer sounds borrowed,** such as "scalable", "modern" or "best practice", ask: "If you didn't have to justify this to anyone, what would you want?"

**When the user is stuck,** offer a different angle:

- What would have to be true for this to work?
- Set the solution aside. What are you trying to make happen?
- What is the smallest version that would still be useful?

**When the idea itself is open,** offer two or three different approaches before narrowing, including the smallest one and doing nothing. Say which you'd pick and why.

## 3. Restate it and get a clear yes

```
Outcome:       <what will be different>
For:           <who benefits>
Why now:       <what prompted it>
Success:       <how we'll check it worked>
Limits:        <what constrains it, and what must not change>
Out of scope:  <what we're not doing>
Assuming:      <anything you filled in yourself>
```

If the user corrects it, restate it. "Whatever you think" isn't agreement: offer two concrete choices. If the work holds several parts that could ship separately, list them with an order, and define only the first.

Once confirmed, offer to write the plan with `plan-architect`. If it was already running, return to it.
