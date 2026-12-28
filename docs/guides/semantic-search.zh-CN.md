# 用文本向量做文档语义检索

[English](semantic-search.md) · [项目首页](../../README.zh-CN.md) · [向量模型](../INDEX.md#embedding)

用户问“怎么装”，文档标题可能是“快速开始”。向量检索可以在没有相同关键词时找出相关段落。先离线验证排序，再决定是否调用模型。

## 选择向量模型

在仓库根目录运行以下命令。第一条按输入单价排序，第二条列出接口和字段。

```sh
python3 examples/python/import_catalog.py --type embedding --price-sort input
python3 examples/python/import_catalog.py --show openai/text-embedding-3-large
```

[比较目录快照](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=embedding&sort=input)时先统一单位。若输入单价为每百万 token 0.10 美元，十万输入 token 的估算费用为 0.01 美元。建立索引和后续查询都要计入输入量。

## 用标准库验证排序

以下向量是手写的教学数据，用来验证余弦相似度排序。无需网络、SDK 或密钥。

```python
from math import hypot

def similarity(a, b):
    if len(a) != len(b) or not hypot(*a) or not hypot(*b):
        raise ValueError("Expected nonzero vectors of equal length")
    return sum(x * y for x, y in zip(a, b)) / (hypot(*a) * hypot(*b))

query = [1.0, 0.1]
docs = {"installation": [0.9, 0.2], "pricing": [0.1, 1.0]}
scores = {name: similarity(query, vector) for name, vector in docs.items()}
print(max(scores, key=scores.get))
```

预期打印 `installation`。如果向量长度不同或出现零向量，先检查数据来源。不要用补零或截断来混合不同模型的结果。

## 换成真实文档

1. 选择一个模型，参考 [OpenAI](../models/openai/text-embedding-3-large.md#call-it) 或 [Alibaba](../models/alibaba/text-embedding-v4.md#call-it) 的请求示例。实际调用可能收费。
2. 按小标题切分文档，保留来源和段落 ID。向 `POST /v1/embeddings` 提供 `model` 和 `input`。单条文本的向量在 `data[0].embedding`。
3. 文档和问题使用相同模型及维度设置。用真实向量替换示例里的 `docs` 和 `query`。切换模型后重新建立索引。
4. 准备几条知道答案的问题，核对正确段落是否进入前三名。若结果不理想，先检查段落是否包含完整上下文。

[离线目录与快照时间](offline-catalog.zh-CN.md) · [密钥配置](https://sandbaseai.github.io/cli/zh/api-key/)
