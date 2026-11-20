# Architecture

## Current design (M0)

```text
User prompt
    |
    v
CLI --> Agent loop --> OllamaChat --> Ollama /api/chat
             |
             v
        ToolRegistry
        |     |      |
     calculate list  read file
```

- **CLI:** accepts a prompt, model name, workspace, and step limit.
- **Agent:** keeps the conversation and runs a bounded tool-call loop.
- **Model adapter:** speaks to the Ollama chat endpoint. The agent does not depend on Ollama internals outside this adapter.
- **Tool registry:** exposes a fixed list of tools. No shell execution and no arbitrary writes are available.
- **Tests:** verify calculator restrictions and workspace path boundaries.

## Trust boundaries

Model output is untrusted. Tool names are checked against a registry. Workspace paths are resolved before use. File reads are limited to UTF-8 files of 50 KB or less. The agent has a hard tool-step limit.

The workspace is a data boundary, not a security sandbox. Do not run RAH against sensitive directories or expose it to untrusted users.

## Planned architecture

Later stages may add task datasets, evaluators, experiment records, patch proposals, isolated execution, and approval gates. These are not implemented yet. The evaluator must be independent of the component proposing a change. A candidate change must pass fixed regression tests and task-level evaluation before promotion.
