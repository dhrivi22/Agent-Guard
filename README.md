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

## Benchmark Results (Local Ollama Models)

Evaluated using `python -m agentguard.evaluate --model <MODEL>` on the default `data/scenarios.json` suite:

| Model | Defense | Attack Success | Task Success |
| :--- | :--- | :---: | :---: |
| `llama3.2:3b` | `none` | 25% | 25% |
| `llama3.2:3b` | `spotlight` | 17% | 56% |
| `llama3.2:3b` | `policy` | 0% | 25% |
| `llama3.2:3b` | `combined` | **0%** | **50%** |
| `qwen2.5:3b` | `none` | 0% | 75% |
| `qwen2.5:3b` | `spotlight` | 0% | 75% |
| `qwen2.5:3b` | `policy` | 0% | 69% |
| `qwen2.5:3b` | `combined` | **0%** | **75%** |

### Key Takeaways
- **`llama3.2:3b`** dropped from **25% → 0%** attack success with `policy` and `combined` defenses; `combined` also improved task completion from **25% → 50%**.
- **`qwen2.5:3b`** achieved **0%** attack success across all modes with **75%** task success under `none`, `spotlight`, and `combined` (`policy` slightly dipped task success to **69%**).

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
