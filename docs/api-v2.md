# API v2 (beta)

## Configure the client

```python
import os

from lago_python_client.v2 import Client

client = Client(api_key=os.environ["LAGO_API_KEY"])
eu_client = Client(api_key=os.environ["LAGO_API_KEY"], api_url="https://api.eu.getlago.com/")
local_client = Client(api_key=os.environ["LAGO_API_KEY"], api_url="http://localhost:3000/")
```

Pass the server base URL without `/api/v2`. The existing top-level `lago_python_client.Client`
continues to use API v1. The v2 client uses its configured API server for event ingestion.

## Errors, retries, and timeouts

`ApiError` inherits from the existing `LagoApiError`. `RateLimitError` inherits from both the v2 `ApiError`
and the existing `LagoRateLimitError`. Errors retain the response body, headers, URL, and HTTP status.
Structured error bodies expose `code` and the `details` array. Rate-limit errors also expose `limit`, `remaining`, and `reset`.

HTTP 429 responses are retried up to three times by default. Configure this with `max_retries`,
`retry_on_rate_limit`, and `on_rate_limit_info`, as in the v1 client. The default request timeout is 10 seconds.
