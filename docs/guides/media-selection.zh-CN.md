# 如何选择图片、视频、语音转写与合成模型

[English](media-selection.md) · [项目首页](../../README.zh-CN.md) · [图片模型](../INDEX.md#image) · [视频模型](../INDEX.md#video) · [音频模型](../INDEX.md#audio)

先确定手头有什么、最后要拿到什么。比如商品详情页已有一张照片，想做动态展示，就从图生视频开始。若只想复用原图的构图和光线描述，可以先提取提示词。

| 已有素材 | 目标 | 查询入口 |
|---|---|---|
| 文字描述 | 生成一张图 | [文生图](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=文生图) |
| 商品照片 | 生成短片 | [图生视频](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=图生视频) |
| 人物照和服装照 | 预览穿着效果 | [虚拟试衣](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=虚拟试衣) |
| 图片和目标提示词 | 提取物体蒙版 | [图像分割](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=图像分割) |
| 已有图片 | 改变观察角度 | [视角调整](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=视角调整) |
| Midjourney V7 的 `prediction_id` | 向画面外扩展内容 | [扩图](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=扩图) |
| 低分辨率图片 | 放大图片 | [图片放大](../models/bytedance/seedvr/upscale/image.md) · [对比图片超分模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=图片超分) |
| 图片或视频 | 提取文字提示词 | [图片反推](../models/sandbase/image-to-prompt.md) · [视频反推](../models/sandbase/video-to-prompt.md) |
| 会议录音 | 生成逐字稿 | [录音转文字](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=录音转文字&type=audio) |
| 讲稿 | 生成旁白 | [文字转语音](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=文字转语音&type=audio) |
| 有背景噪音的录音 | 减少噪音，保留说话声 | [音频降噪](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=音频降噪) |
| 混合音轨 | 分离人声和伴奏 | [人声分离](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=人声分离) |
| 有对白的视频 | 替换或翻译对白 | [视频配音](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=视频配音) |

已有完整台词，需要生成与视频同步的新音轨时，可查看 [Seed Audio](../models/bytedance/seed-audio/1.5/video-dubbing.md)。需要把原片对白译成另一种语言时，可查看 [ElevenLabs Dubbing](../models/elevenlabs/dubbing.md)。

## 在本地检查输入

从本仓库根目录运行，Windows 可将 `python3` 换成 `py -3`。下面只读本地快照，不上传素材。

```sh
python3 examples/python/import_catalog.py --search "图片生成视频" --type video --limit 3
python3 examples/python/import_catalog.py --show sandbase/image-to-prompt --json
python3 examples/python/import_catalog.py --show sandbase/video-to-prompt --json
```

在 JSON 中查看 `input_schema.properties`。有些字段可以互相替代，即使没有统一的必填字段，也不能直接发送空请求。

- 图片反推可提供 `image_url`（公开 HTTPS 图片），或 `image`（JPEG、PNG、WebP 的 Base64 或数据 URL，最大 1.5 MB）。
- 视频反推可提供 `video_url`（公开 HTTPS 的 MP4、MOV 或 WebM，最大 20 MB，只读取前 60 秒）。还可以按记录说明使用 `video` 或 `frames`。

## 录音转文字还是文字转语音？

在仓库根目录运行以下命令，只查看参数，不会上传录音或生成语音。

```sh
python3 examples/python/import_catalog.py --show cohere/transcribe --json
python3 examples/python/import_catalog.py --show alibaba/qwen-audio-3-tts --json
```

查看 `input_schema.required`。转写会议录音时，[Cohere Transcribe](../models/cohere/transcribe.md) 需要 `audio`，支持 MP3 和 WAV 等格式。朗读讲稿时，[Qwen Audio 3 TTS](../models/alibaba/qwen-audio-3-tts.md) 需要 `text`。两者均为异步任务。处理会议录音前请确认已获授权，不要为测试公开私人录音。

## 30 分钟会议录音转文字要多少钱？

在上面的转写结果中，查看 `pricing.model`。值为 `formula` 时，先读 `pricing.formula`，再看参考价。

以 `cohere/transcribe` 的目录快照为例，音频时长向上取整到秒，每小时 0.25 美元。能读取时长时，30 分钟的估算为 `1800 × 0.25 ÷ 3600 = 0.125` 美元。目录中的 0.004167 美元是参考价，不能直接乘以录音文件数。

如果读不到时长，这版公式用 600 秒代入。批量处理前，先核对实时公式和每段录音的时长。

## 调用前检查

只使用有权处理的素材。不要把私有链接或带签名的下载地址贴到公开页面。核对 `pricing` 和 `modes`，再打开所选模型的调用示例。实际执行可能收费。异步请求返回任务 ID 时，保存该 ID 查询状态，避免重复提交。

网页先显示名称和标签匹配，加载描述后结果可能增加。要复现同事的筛选，使用[离线目录指南](offline-catalog.zh-CN.md)并核对快照时间。
