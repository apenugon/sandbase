# 用 Python 检查 DeepSeek 免费模型的聊天请求

[English](free-chat.md) · [语言模型](../INDEX.md#llm)

已有 `check_free_chat.py` 诊断结果？[在浏览器中提取 UTC 时间和请求 ID](https://sandbaseai.github.io/cli/zh/free-models/#trace-reader)。诊断内容仅在本机处理，无需重试或充值。

[在浏览器中查找 DeepSeek 免费聊天模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=deepseek&type=llm&free=1)，无需安装或登录。复制完整的模型 ID，保留 `:free` 后缀。去掉后缀可能会选中收费型号。

在 SandBase 仓库根目录打开终端，使用 Python 3.9 或更高版本。运行 `python3 examples/python/import_catalog.py --free-only --type llm --search deepseek` 查看本地目录。目录快照无法确认账户资格。

## 发送一次请求

只选下方一个型号。先预览并核对完整 ID、当前价格和工作区资格。预览无需密钥，也不会联网。要实际测试，请在本地私下设置环境变量 `SANDBASE_API_KEY`。带 `--send` 的命令会发送一道固定算术题，可能消耗配额。脚本不会自动重试或切换型号。

只有完整的 `--send` 才会发送请求。不要把密钥放在命令行参数中。

### 在本地检查密钥

在 [Bash 或 Zsh](https://sandbaseai.github.io/cli/zh/api-key/#shell) 或 [PowerShell](https://sandbaseai.github.io/cli/zh/api-key/#powershell) 中设置密钥后，在同一终端运行 `python3 examples/python/check_free_chat.py --check-key`。Windows 安装了 Python 启动器时，本文的 `python3` 可换为 `py -3`。这一步只检查格式，不会联网，也无法验证权限或余额。

### Flash

离线预览会显示 JSON 请求正文，包括提示词和输出上限。预览不会发送请求，也不会显示密钥。

[核对当前价格](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free) · 离线预览

```sh
python3 examples/python/check_free_chat.py --model deepseek/deepseek-v4.1-flash:free
```

已收到 402？[排查 Flash 的免费资格](https://sandbaseai.github.io/cli/zh/free-models/?model=deepseek%2Fdeepseek-v4.1-flash%3Afree#http-402)，无需充值或重试。

仅在首次测试时按需发送一次，可能消耗额度。

```sh
python3 examples/python/check_free_chat.py --model deepseek/deepseek-v4.1-flash:free --send
```

### Flash-1214

[核对当前价格](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-1214-free) · 离线预览

```sh
python3 examples/python/check_free_chat.py --model deepseek/deepseek-v4.1-flash-1214:free
```

已收到 402？[排查 Flash-1214 的免费资格](https://sandbaseai.github.io/cli/zh/free-models/?model=deepseek%2Fdeepseek-v4.1-flash-1214%3Afree#http-402)，无需充值或重试。

仅在首次测试时按需发送一次，可能消耗额度。

```sh
python3 examples/python/check_free_chat.py --model deepseek/deepseek-v4.1-flash-1214:free --send
```

如需验证流式响应，在所选命令末尾加 `--stream`。再次执行带 `--send` 的命令会另外发送一次请求。

## 查看结果

- `Preview only` 表示仅预览。HTTP 200 且 `result` 为 `verified` 表示收到答案 42，流式响应还必须包含 `[DONE]`。
- 401 请检查密钥及所属工作区。402 请核对完整的 `:free` 后缀、模型条款及账户资格。
- 429 表示限流，503 表示服务暂不可用。请按 `retry_after_seconds` 等待相应秒数，或等到 `retry_at_utc` 指定的 UTC 时间。没有提示时请稍后再试。503 无法证明零余额账户是否通过检查。
- `network_error` 时先核查连接和请求历史。超时无法确认服务端是否已收到请求。

查看[中文排错指南](https://sandbaseai.github.io/cli/zh/free-models/#status)。联系支持时仅提供 UTC 时间和请求 ID（如有），请勿分享密钥、完整请求头或原始响应。

## 离线提取反馈信息

如果终端里还保留着原诊断结果，先在仓库根目录运行下面的命令。看到提示后，只粘贴诊断脚本输出的单行 JSON，按回车。无需保存文件、提供密钥或重新请求。核对后只分享 `utc` 和可用的 `request_id`。

```sh
python3 examples/python/check_free_chat.py --support-report -
```

如果已将原诊断脚本的 JSON 输出保存为 report.json，请在仓库根目录运行以下命令。它只在本地提取 UTC 时间和可用的请求 ID。发送前请核对输出，保留原文件，不要上传。

```sh
python3 examples/python/check_free_chat.py --support-report report.json
```

零余额工作区返回 HTTP 402 时，先查看[已有反馈 #3](https://github.com/sandbaseai/sandbase/issues/3)。其他免费模型故障可使用[公开反馈表](https://github.com/sandbaseai/sandbase/issues/new?template=free-model.yml)。请勿附上诊断文件。
