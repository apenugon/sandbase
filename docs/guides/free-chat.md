# Test a SandBase DeepSeek free chat request

[简体中文](free-chat.zh-CN.md) · [Language models](../INDEX.md#llm)

Already have a `check_free_chat.py` report? [Extract the UTC time and request ID in your browser](https://sandbaseai.github.io/cli/free-models/#trace-reader). The report stays on your device. No retry or top-up is needed.

[Browse free DeepSeek chat models](https://sandbaseai.github.io/cli/catalog/#filters=q=deepseek&type=llm&free=1) without installing anything or signing in. Copy the full model ID including `:free`. Removing the suffix may select a paid model.

Use [check_free_chat.py](../../examples/python/check_free_chat.py) to distinguish an HTTP 402 response from a busy upstream service or an incomplete stream. Python 3.9+ is sufficient. Run from the repository root.

## Find free model IDs offline

Run `python3 examples/python/import_catalog.py --free-only --type llm` to list chat model IDs ending in `:free`. Add `--search deepseek` to narrow the list. A plain keyword search for `free` can also match descriptions of paid services. A snapshot cannot confirm eligibility for a particular account.

## Send one request

Choose **one** model. Preview offline without a key and check its exact ID, current terms and workspace eligibility. For a live test, set `SANDBASE_API_KEY` privately in your environment. Each command with `--send` sends a fixed arithmetic question once and can consume quota. The script never retries or switches models.

Only the full `--send` flag sends a request. Keep API keys out of command-line arguments.

### Check the key locally

[Set the key in Bash or Zsh](https://sandbaseai.github.io/cli/api-key/#shell) or [use PowerShell](https://sandbaseai.github.io/cli/api-key/#powershell). Run `python3 examples/python/check_free_chat.py --check-key` in that terminal. On Windows with the Python launcher, replace `python3` with `py -3` throughout this guide. This checks formatting only. It cannot verify access or balance.

### Flash

The offline preview shows the JSON request body, including the prompt and output limit. It sends nothing and omits your key.

[Check current pricing](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free) · Offline preview

```sh
python3 examples/python/check_free_chat.py --model deepseek/deepseek-v4.1-flash:free
```

Already received HTTP 402? [Check Flash eligibility](https://sandbaseai.github.io/cli/free-models/?model=deepseek%2Fdeepseek-v4.1-flash%3Afree#http-402) without topping up or retrying.

Optional first live test. Send once only. This may consume quota.

```sh
python3 examples/python/check_free_chat.py --model deepseek/deepseek-v4.1-flash:free --send
```

### Flash-1214

[Check current pricing](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-1214-free) · Offline preview

```sh
python3 examples/python/check_free_chat.py --model deepseek/deepseek-v4.1-flash-1214:free
```

Already received HTTP 402? [Check Flash-1214 eligibility](https://sandbaseai.github.io/cli/free-models/?model=deepseek%2Fdeepseek-v4.1-flash-1214%3Afree#http-402) without topping up or retrying.

Optional first live test. Send once only. This may consume quota.

```sh
python3 examples/python/check_free_chat.py --model deepseek/deepseek-v4.1-flash-1214:free --send
```

Add `--stream` for streaming. Running another command with `--send` makes another request.

## Read the diagnostic report

For 429 or 503, wait the indicated `retry_after_seconds` or until `retry_at_utc` if supplied.

On failure, `next_step` explains what to check. For example, `"status": 503` means the service was unavailable for that request. Keep the same `:free` ID if you try again later. A 503 does not tell you whether a zero-balance account would pass a billing check.

[Status guide](https://sandbaseai.github.io/cli/free-models/#status) · [中文状态码说明](https://sandbaseai.github.io/cli/zh/free-models/#status)

| Result | What to do |
|---|---|
| 200 and `verified` | The reply was 42. For streaming, the script also received the completion marker. This verifies only that request and workspace. |
| 200 with another result | Check for a truncated stream, an embedded error or an unexpected reply. |
| 401 | Check which workspace issued the key and whether it is active. |
| 402 | Confirm the exact ID, current terms and workspace eligibility. If the free ID still returns 402, keep the diagnostic details for support. |
| 429 | Wait for the rate limit to reset. |
| 503 | The service was unavailable. Try later. This response cannot establish whether the zero-balance check passed. |
| `network_error` | Check connectivity. A timeout alone cannot tell you whether the service received the request. |

The output includes UTC time, model ID, streaming flag, HTTP status when available and a result label. A request ID is included only when the response supplies a recognized format. Share the minimum needed with support. Keep keys, account identifiers, full headers and raw responses private.

## Extract trace details offline

If the diagnostic is still in your terminal, run this command from the repository root first. At the prompt, paste only the single JSON line from the original diagnostic and press Enter. No file, API key or second request is needed. Review the output before sharing only `utc` and, if present, `request_id`.

```sh
python3 examples/python/check_free_chat.py --support-report -
```

If you saved the original diagnostic JSON as report.json, run this from the repository root. It extracts only the UTC time and optional request ID offline. Review the output before sharing and keep the file private.

```sh
python3 examples/python/check_free_chat.py --support-report report.json
```

For HTTP 402 on a zero-balance workspace, check [issue #3](https://github.com/sandbaseai/sandbase/issues/3) first. For other free model failures, use the [public report form](https://github.com/sandbaseai/sandbase/issues/new?template=free-model.yml). Keep diagnostic files private.
