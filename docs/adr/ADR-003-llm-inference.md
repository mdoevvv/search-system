# ADR-003: LLM Inference — Ollama + Qwen2.5-7B-Instruct

## Context
Need local, free, no-API-key text generation for the answer-synthesis step,
runnable on consumer hardware.

## Decision
Use **Ollama** as the local model server, defaulting to **Qwen2.5-7B-Instruct**,
swappable via config.

## Alternatives Considered
- **Raw llama.cpp**: more low-level control over quantization and inference
  parameters, but significantly more setup friction with no clear benefit at
  this project's stage.
- **vLLM**: built for high-throughput serving; overkill for a single-user
  local project, heavier GPU requirements.
- **LM Studio**: good UX, but less scriptable/automatable than Ollama's HTTP
  API for a service we're building programmatically.

## Why This Decision
Ollama exposes an OpenAI-compatible local HTTP API, supports trivial model
swapping (a one-line config change), and Qwen2.5-7B is currently one of the
strongest fully-open instruction-tuned models at a size that runs on
consumer hardware.

## Consequences
- Generation quality/latency is bounded by local hardware — worth being
  explicit about in eval results and interview discussion (a "what would
  change with more compute" talking point).
- Model swaps (e.g., trying Llama 3.1 or Gemma2) are cheap to experiment with
  because of the `LLMPort` abstraction (ADR-001).
