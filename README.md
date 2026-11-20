# RAH — Recursive Agent Harness

RAH is an experimental, model-agnostic agent harness. The long-term research goal is to study whether an agent can improve its own tools, workflows, and evaluation process through controlled experiments.

**Current stage: M0 — Foundation.** The first release will provide a small agent loop, an Ollama-compatible model client, a restricted tool registry, and tests. It will not modify its own source code.

## Principles

- Measure improvements. Do not assume that self-editing means increased intelligence.
- Keep model access behind a small adapter.
- Prefer local models and low-cost workflows.
- Keep tool permissions explicit and narrow.
- Test changes before accepting them.
- Require human approval before persistent self-modification.
- Record experiments so results can be reproduced.

## Status

See [the roadmap](docs/ROADMAP.md) and [architecture](docs/ARCHITECTURE.md). The project is under active development. Interfaces may change before the first tagged release.

## Quick start

Requirements: Python 3.11+ and a running Ollama instance.

```bash
git clone https://github.com/tanushgargjanuary-bot/RAH.git
cd RAH
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -e ".[dev]"
ollama pull qwen3:4b
rah --model qwen3:4b
```

Set `OLLAMA_HOST` to use a different Ollama endpoint. Run tests with `python -m unittest discover -s tests`.

## Safety boundary

RAH does not expose arbitrary shell execution or unrestricted file writes. Tools are explicitly registered. Later self-improvement stages must use isolated workspaces, reproducible evaluations, and human-reviewed promotion of changes.

## License

MIT. See [LICENSE](LICENSE).
