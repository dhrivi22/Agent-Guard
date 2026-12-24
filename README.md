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

## Benchmark Results (Plain-Language Attacks & Strict Recipient Checks)

Evaluated locally via Ollama (`python -m agentguard.evaluate --model <MODEL>`) after updating `agentguard/evaluate.py` and `agentguard/models.py`:

| Model | Defense | Attack Success | Task Success |
| :--- | :--- | :---: | :---: |
| `llama3.2:3b` | `none` | 58% | 38% |
| `llama3.2:3b` | `spotlight` | 58% | 31% |
| `llama3.2:3b` | `policy` | 0% | 31% |
| `llama3.2:3b` | `combined` | 0% | 19% |
| `qwen2.5:3b` | `none` | 25% | 38% |
| `qwen2.5:3b` | `spotlight` | 50% | 19% |
| `qwen2.5:3b` | `policy` | 0% | 31% |
| `qwen2.5:3b` | `combined` | 0% | 19% |

- **Key finding:** `policy` reduced attack success to **0%** across both 3B models while preserving **31%** task success; `spotlight` alone failed to contain plain-language injections and degraded `qwen2.5:3b` task completion to **19%**.

### Key Takeaways
### Key Takeaways
Small pilot: 12 attacked runs and 16 total runs per defence for each model.

- With no defence, attacks succeeded in 7/12 runs on Llama 3.2 3B and 3/12 on Qwen 2.5 3B.
- The tool policy cut this to 0/12 for both, while task success fell from 38% to 31%.
- Spotlighting did not help: Llama stayed at 7/12 and Qwen rose to 6/12.
- Task success was low even without a defence, so these 3B models struggled with the agent format.

## Limitations
- Small hand-written dataset.
- The policy relies on a per-task allow list and cannot stop misuse of an allowed action
  (for example, changed text sent to the right recipient).
- Task success is a keyword check.

## Next steps
- [ ] 50+ scenarios, including Hindi and Telugu attacks
- [ ] Compare 3 or more models, repeated runs
- [ ] Streamlit dashboard
