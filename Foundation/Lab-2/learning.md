# Lab 2 — Model Providers (Cheat Sheet)

> **Purpose**: Quick‑recall notes for Model Providers in Strands Agents.
> Use this file when you return after a break to instantly remember *what*, *why*, and *how* — without rereading full documentation.

---

## 1. What is a Model Provider?

A **Model Provider** is the execution layer that connects a Strands Agent to an actual LLM.

It handles:

* Sending prompts to the model
* Receiving responses (streaming or non‑streaming)
* Converting provider‑specific formats into Strands events

The agent **never talks to the model directly**.

---

## 2. Mental Model (Lock This In)

```
Agent
 └── Model Provider
       └── Foundation Model
```

Examples:

* BedrockModel → Claude
* OllamaModel → LLaMA / Mistral (local)
* LiteLLMModel → Azure OpenAI / OpenAI / Anthropic / etc.

---

## 3. Why Model Providers Exist

Model providers give you:

* Vendor independence
* Same agent logic across clouds and local setups
* Easy switching between models
* Clean separation of concerns

Agent logic **does not change** when you change providers.

---

## 4. Provider Selection in Strands

You select a provider by **how you configure the model**.

### Bedrock (implicit)

```python
Agent(model="anthropic.claude-3-5-sonnet")
```

### Ollama (explicit)

```python
from strands.models.ollama import OllamaModel
OllamaModel(model_id="llama3.2")
```

### LiteLLM (explicit)

```python
from strands.models.litellm import LiteLLMModel
LiteLLMModel(model_id="azure/gpt-4.1-mini")
```

---

## 5. LiteLLM Provider (Key Idea)

LiteLLM is a **universal adapter**.

```
Strands Agent
   ↓
LiteLLM Provider
   ↓
Any supported LLM (Azure, OpenAI, Anthropic, etc.)
```

Benefits:

* One provider, many vendors
* Same agent + tools
* Environment‑variable‑based auth

---

## 6. Streaming & Providers

* Streaming is implemented by the **model provider**
* Agent only requests streaming
* Providers emit events

```python
invocation_state={"stream": False}
```

Use non‑streaming for:

* Local testing
* Repeated executions
* Stability

---

## 7. Tool Output Constraints (Very Important)

Different providers have different tolerance for tool outputs.

| Provider | Tool Output Style            |
| -------- | ---------------------------- |
| Bedrock  | Rich structured JSON OK      |
| LiteLLM  | Structured or string OK      |
| Ollama   | **Simple strings preferred** |

Rule of thumb:

> Tool outputs must match the **strictest provider** you use.

---

## 8. Provider Responsibilities

Model providers:

* Execute inference
* Handle streaming protocol
* Handle provider‑specific limits
* Surface provider errors

Model providers do **NOT**:

* Decide tool usage
* Access filesystem or APIs
* Store memory
* Control agent logic

---

## 9. Common Misconceptions

❌ Provider = model
❌ Switching providers changes agent logic
❌ Streaming is an agent feature
❌ Tools depend on provider

✅ Providers are adapters
✅ Agents are stable

---

## 10. When to Use Which Provider

### Bedrock

* AWS‑native
* Enterprise compliance
* Production workloads

### Ollama

* Local development
* Offline / on‑prem
* Fast iteration

### LiteLLM

* Multi‑vendor strategy
* Azure / OpenAI usage
* Easy provider switching

---

## 11. Foundation Takeaway

> Agents orchestrate.
> Model providers execute.
> Models generate intelligence.

Keep these layers separate.

---

## 12. One‑Line Summary

> **Model Providers abstract where and how inference runs, allowing agents to stay consistent while models change.**

---

**Status**: Lab 2 — Complete
