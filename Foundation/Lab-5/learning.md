# Lab 5 — Advanced Processing of Agents’ Responses

## Purpose of this Lab

Lab 5 focuses on **observability and control of agent execution**.
It teaches how to see *what an agent is doing while it runs*, instead of only receiving a final response.

This lab is critical for:

* Debugging agents
* Streaming responses in real time
* Understanding tool usage
* Building production-grade agent services (FastAPI, APIs, backends)

---

## Core Mental Model

> **An agent does not return an answer. An agent emits events.**

Execution looks like:

```
Model thinks
→ emits text
→ decides to call tool
→ tool executes
→ tool returns result
→ model may OR may not speak again
→ execution stops
```

There is **no guarantee** of a final natural-language response.

---

## Why This Lab Exists

Without Lab 5:

* Agents feel "stuck"
* Tool calls look invisible
* Failures are hard to debug

With Lab 5:

* You see model output
* You see tool execution
* You understand stop conditions

---

## Two Ways to Intercept Agent Execution

Strands provides **two interception mechanisms**.

---

## 1. `stream_async` (Async Iterators)

### What it is

`stream_async` exposes agent execution as an **asynchronous stream of events**.

```python
async for event in agent.stream_async(prompt):
    handle(event)
```

You control:

* What to show
* What to ignore
* When to stop

---

### When to Use

Use `stream_async` when building:

* FastAPI services
* WebSockets
* Streaming UIs
* Async backends

If your application is **async**, this is the correct mechanism.

---

## 2. Callback Handlers

### What they are

Callback handlers are **hooks** invoked by Strands during execution.

They allow observation without controlling execution.

Examples of usage:

* Logging
* Metrics
* Tracing
* Auditing

Callbacks **observe**, they do not influence agent reasoning.

---

## Key Difference

| Aspect     | stream_async     | Callback Handlers   |
| ---------- | ---------------- | ------------------- |
| Control    | You control loop | Agent controls loop |
| Use case   | Streaming output | Observability       |
| Complexity | Higher           | Lower               |

They are **complementary**, not alternatives.

---

## Critical Lesson: Tool Calls ≠ Final Answer

A common mistake:

> Assuming the model will explain tool results.

Reality:

* The model may stop after tools
* No final explanation is guaranteed

If you want a final answer:

* You must **enforce it**
* Or explicitly request a summary

---

## Event Shape Reality (Very Important)

Do **not** assume a fixed schema.

Events may contain:

* `data`
* `result`
* no `type`
* provider-specific fields

Correct approach:

> Stream **any printable textual payload** defensively.

---

## Why Streaming Looked “Stuck”

The stream was not stuck.

What actually happened:

* Agent executed tools
* Model stopped emitting tokens
* Client waited for text that never came

This is expected behavior.

---

## Production-Grade Streaming Rules

1. Always send early bytes (heartbeat)
2. Stream tool results explicitly
3. Do not over-filter events
4. Send an explicit end marker
5. Never assume model will summarize

---

## Why Lab 5 Is Critical for AWS Labs

Lab 5 enables:

* Seeing IAM failures
* Debugging Bedrock calls
* Understanding DynamoDB / SSM access
* Observing tool boundaries

Without this lab, AWS integration feels random.

---

## One-Line Summary

> **Lab 5 teaches how to observe agent execution instead of guessing what happened.**

---

## S
