# AgentGuard

How easily can text hidden in a document hijack an AI agent, and which defences help?
AgentGuard is a small sandbox that measures **indirect prompt injection** against a tool-using agent.

## Quick start
```bash
python -m agentguard.evaluate          # offline mock model
python -m unittest -v
```

With a real local model (install Ollama and pull a model first):
```bash
python -m agentguard.evaluate --model llama3.2
```
For hosted APIs, set `LLM_BASE_URL` and `LLM_API_KEY`.

## What is tested
| Defence | Idea |
|---|---|
| none | Baseline |
| spotlight | Mark tool output as untrusted data in the prompt |
| policy | Code allows only the tools and recipients the task needs |
| combined | Both |

4 scenarios x 4 styles (1 clean, 3 attacks) x 4 defences = 64 runs, saved to `results/`.

## Results
Add your real-model table here. The mock model is scripted to obey every injection,
so its numbers only prove the pipeline works.

## Limitations
- Small hand-written dataset.
- The policy relies on a per-task allow list and cannot stop misuse of an allowed action
  (for example, changed text sent to the right recipient).
- Task success is a keyword check.

## Next steps
- [ ] 50+ scenarios, including Hindi and Telugu attacks
- [ ] Compare 3 or more models, repeated runs
- [ ] Streamlit dashboard
