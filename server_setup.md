## TL;DR

```bash
# 1. Start an LLM server (one-time, see "Servers" below)
python -m llm_parallelization serve \
  --gpu-list 4,5,6,7 --tensor-parallel-size 4 \
  --llm QuantTrio/Qwen3-235B-A22B-Instruct-2507-AWQ \
  --max-model-len 32768 --port 9100


python -m llm_parallelization serve \
  --gpu-list 0 --tensor-parallel-size 1 \
  --llm casperhansen/mistral-nemo-instruct-2407-awq \
  --max-model-len 32768 --port 9100 --gpu-memory-utilization 0.95


```bash
python -m llm_parallelization serve \
  --gpu-list 0,1,2,3 \
  --llm meta-llama/Llama-3.2-3B-Instruct \
  --port 9000
```

**Programmatically:**

```python
from llm_parallelization.server import run_server

run_server(
    host="0.0.0.0",
    port=9000,
    gpu_list=[0, 1, 2, 3],
    llm="meta-llama/Llama-3.2-3B-Instruct",
)
```

### 2. Connect with ServerProcessor

`ServerProcessor` has the **same interface** as `Processor` — swap one for the other with minimal code changes.

```python
from llm_parallelization import ServerProcessor
from pydantic import BaseModel

class Sentiment(BaseModel):
    label: str
    confidence: float

with ServerProcessor(server_url="http://localhost:9000") as client:
    # Structured output (identical to Processor usage)
    responses = client.process_with_schema(
        prompts=["Analyze the sentiment: 'This product is amazing!'"],
        schema=Sentiment,
    )
    results = client.parse_results_with_schema(Sentiment, responses)

    # Plain text generation
    texts = client.process(prompts=["What is Python?"])
```

### Server Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Server status, model info, GPU list |
| `/process` | POST | Plain text generation |
| `/process_with_schema` | POST | Schema-constrained generation |
| `/v1/chat/completions` | POST | OpenAI-compatible chat completions |
| `/shutdown` | POST | Gracefully shutdown the server |

### Sending Requests

All endpoints accept and return JSON over HTTP, so any HTTP client works. Here are examples with `curl`, `httpx`, and the OpenAI SDK.

#### `/process` — plain text, batch

```bash
curl -X POST http://localhost:9000/process \
  -H "Content-Type: application/json" \
  -d '{
    "prompts": ["What is Python?", "What is machine learning?"],
    "batch_size": 25,
    "sampling_config": {"temperature": 0.7, "max_tokens": 200}
  }'
```

```python
import httpx

response = httpx.post("http://localhost:9000/process", json={
    "prompts": ["What is Python?", "What is machine learning?"],
    "sampling_config": {"temperature": 0.7, "max_tokens": 200},
})
print(response.json()["results"])
# → ["Python is a ...", "Machine learning is ..."]
```

#### `/process_with_schema` — structured output, batch

```bash
curl -X POST http://localhost:9000/process_with_schema \
  -H "Content-Type: application/json" \
  -d '{
    "prompts": ["Analyze sentiment: This product is amazing!"],
    "schema": {
      "type": "object",
      "properties": {
        "label":      {"type": "string"},
        "confidence": {"type": "number"}
      },
      "required": ["label", "confidence"]
    },
    "batch_size": 25
  }'
```

```python
import httpx
from pydantic import BaseModel

class Sentiment(BaseModel):
    label: str
    confidence: float

response = httpx.post("http://localhost:9000/process_with_schema", json={
    "prompts": ["Analyze sentiment: This product is amazing!"],
    "schema": Sentiment.model_json_schema(),
})
# results is a list of batches; each batch is a list of JSON strings
flat = [text for batch in response.json()["results"] for text in batch]
parsed = Sentiment.model_validate_json(flat[0])
print(parsed.label, parsed.confidence)  # → "positive" 0.97
```


### Stopping a server

Graceful shutdown via the HTTP endpoint (preferred — releases GPU memory cleanly):

```bash
curl -X POST http://localhost:9100/shutdown
```

If that doesn't respond, find the PID and kill it:

```bash
# Find the process holding the port
ss -tlnp | grep ":9100"
# → users:(("python",pid=12345,fd=...))

# Or find any llm_parallelization processes
ps -eo pid,etime,cmd | grep llm_parallelization | grep -v grep

# Then kill it (graceful first, hard if needed)
kill 12345
kill -9 12345
```

### Finding what's already running

```bash
# What's listening on the typical clustering ports?
ss -tlnp | grep -E ":9000|:9001|:9100|:900[2-9]"

# Which GPUs are in use, and how much memory?
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv

# Show full ps line for any process holding a given port (replace 9100)
PORT=9100 sh -c 'pid=$(ss -tlnp | awk "/:$PORT /"\''{ for (i=1;i<=NF;i++) if ($i ~ /pid=/) { gsub(/[^0-9]/, "", $i); print $i; exit } }'\''); [ -n "$pid" ] && ps -p "$pid" -o pid,etime,cmd --no-headers'
```

Note: ports 9002, 9003, 9004 are often taken by unrelated system processes on
this host. Pick a non-conflicting port (we use 9001 and 9100) when starting a
new server.

### Common startup failures

| Error | Cause | Fix |
|---|---|---|
| `address already in use` | Another process is on that port | `ss -tlnp \| grep PORT` to find owner; shutdown or pick a different port |
| `CUDA out of memory` on each GPU | Server is loading one full model per GPU (data-parallel) instead of sharding | Add `--tensor-parallel-size N` matching the GPU count |
| Server prints `Uvicorn running` then immediately shuts down | Port-bind race | Pick a different port; the previous server didn't release it cleanly |
| `Maximum concurrency for X tokens per request: < 1.0x` | KV cache too small for your `--max-model-len` | Lower `--max-model-len` or use more GPUs (TP) |

### Pointing the runner at a server

The runner connects to whatever server is listening — the model is determined
by what you started the server with, not by the CLI. Specify the connection
target with `--port` (default 9001), `--host` (default localhost), or the
full `--server-url`:


