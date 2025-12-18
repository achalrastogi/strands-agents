# Foundation Level — Strands Agents (Cheat Sheet)

> **Purpose**: This file is a quick-refresh reference for core Strands Agent concepts discussed during the foundation learning phase. It is intentionally concise and practical, designed for fast recall when returning to the project.

---

## 1. What a Strands Agent Is

An **Agent** is not a simple function call.

**Mental model**:

```
Prompt → Think → Decide → Call tools → Produce response
```

Key points:

* Agents perform **multi-step execution**
* Tool calls are part of reasoning, not output
* Execution is event-driven and async

---

## 2. Model Provider (Behind the Scenes)

* A **model provider** is the adapter between Strands and the LLM backend
* Example: AWS Bedrock → Anthropic Claude
* You do NOT manage this directly

```python
Agent(model="anthropic.claude-3-5-sonnet-20241022-v2:0")
```

Strands:

* Handles auth
* Handles request/response format
* Handles streaming protocol

---

## 3. Tools

### What tools are

* Deterministic Python functions
* Registered with the agent
* Called by the agent during execution

```python
@tool
def weather():
    return "sunny"
```

### Key rules

* Tools do NOT think
* Tools do NOT call the LLM
* Tools return structured data

---

## 4. Agent Tool Invocation

### Agent decides tool usage

```python
agent("write a table of 5")
```

### Direct tool call (bypass reasoning)

```python
agent.tool.calculator(expression="5*10")
```

Use direct calls for:

* Debugging
* Pre-computation
* Tool chaining

---

## 5. Streaming vs Non-Streaming

### Streaming (default)

```python
agent("prompt")
```

* Emits events incrementally
* Required for callbacks
* Fragile in repeated local tests

### Non-streaming (safe for learning)

```python
agent("prompt", invocation_state={"stream": False})
```

---

## 6. `invocation_state`

* Structured execution context for a single agent call
* Replaces deprecated `**kwargs`

```python
agent(
    "prompt",
    invocation_state={"stream": False}
)
```

Future use cases:

* Tracing
* Retry policies
* Correlation IDs

---

## 7. Logging (Python Logging, not Agent Output)

* Strands uses Python `logging`
* Silent by default
* Controlled via `strands` logger

```python
logging.getLogger("strands").setLevel(logging.DEBUG)
```

Logging shows:

* Execution lifecycle
* Tool invocation
* Errors

---

## 8. Agent Streaming Output vs Logs

| Output Type       | Controlled By   |
| ----------------- | --------------- |
| Tool #1, Tool #2  | Agent streaming |
| [INFO] strands... | Python logging  |
| LLM text response | Model output    |

These are **independent channels**.

---

## 9. Callback Handlers

Callbacks observe agent execution in real time.

They can capture:

* Model tokens
* Tool start/end
* Errors
* Completion

They:

* Do NOT affect reasoning
* Do NOT change output

---

## 10. `stream_async`

* Low-level async event stream
* Used internally by model providers
* Drives tool calls and callbacks

You usually interact with it indirectly via:

```python
agent("prompt")
```

---

## 11. Python Buffering (`-u` flag)

```bash
py -u example.py
```

* Forces unbuffered stdout/stderr
* Required for real-time streaming visibility
* Strongly recommended for agent development

---

## 12. Shell Tool Limitation

* `shell` tool is POSIX-only
* Does NOT work on native Windows

Options:

* Use WSL
* Use Docker
* Write a subprocess-based custom tool

---

## 13. Common Pitfalls

* Confusing tool logs with Python logging
* Printing agent output twice
* Reusing streaming agent rapidly
* Using deprecated `**kwargs`
* Expecting shell tool to work on Windows

---

## 14. Foundation Takeaway

> Agents are **event-driven systems**, not chat APIs.

Understanding:

* Execution lifecycle
* Tool boundaries
* Streaming behavior
* Observability

Execution lifecycle is the journey, tool boundaries define responsibilities, streaming behavior reveals progress, and observability makes agents debuggable.

---

**Status**: Foundation concepts complete
