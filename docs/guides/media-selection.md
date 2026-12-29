# Choose models for images, video, transcription and speech synthesis

[简体中文](media-selection.zh-CN.md) · [Project home](../../README.md) · [Image models](../INDEX.md#image) · [Video models](../INDEX.md#video) · [Audio models](../INDEX.md#audio)

Start with the asset you have and the output you need. For example, animate a product photo with an image-to-video model. To reuse a description of the lighting or composition, extract a prompt instead.

| Starting point | Goal | Where to look |
|---|---|---|
| Written description | Generate an image | [Text to image](https://sandbaseai.github.io/cli/catalog/#filters=q=text-to-image) |
| Product photo | Generate a clip | [Image to video](https://sandbaseai.github.io/cli/catalog/#filters=q=image-to-video) |
| Person and garment photos | Preview the fit | [Virtual try-on](https://sandbaseai.github.io/cli/catalog/#filters=q=virtual+try+on) |
| Image and object prompt | Extract an object mask | [Image segmentation](https://sandbaseai.github.io/cli/catalog/#filters=q=image+segmentation) |
| Existing image | Change the viewing angle | [Change viewpoint](https://sandbaseai.github.io/cli/catalog/#filters=q=change+viewpoint) |
| Midjourney V7 `prediction_id` | Extend the scene beyond its edges | [Image outpainting](https://sandbaseai.github.io/cli/catalog/#filters=q=image+outpainting) |
| Small image | Increase resolution | [Image upscaling](../models/bytedance/seedvr/upscale/image.md) · [Compare image super-resolution models](https://sandbaseai.github.io/cli/catalog/#filters=q=image%20super%20resolution) |
| Picture or clip | Extract a written prompt | [Image to prompt](../models/sandbase/image-to-prompt.md) · [Video to prompt](../models/sandbase/video-to-prompt.md) |
| Meeting recording | Get a transcript | [Transcribe a recording](https://sandbaseai.github.io/cli/catalog/#filters=q=transcribe+recording&type=audio) |
| Script | Create narration | [Text to speech](https://sandbaseai.github.io/cli/catalog/#filters=q=text-to-speech&type=audio) |
| Noisy recording | Reduce background noise while keeping speech | [Audio denoising](https://sandbaseai.github.io/cli/catalog/#filters=q=audio+denoising) |
| Mixed track | Separate vocals and accompaniment | [Stem separation](https://sandbaseai.github.io/cli/catalog/#filters=q=stem+separation) |
| Video with dialogue | Replace or translate dialogue | [Video dubbing](https://sandbaseai.github.io/cli/catalog/#filters=q=video+dubbing) |

With a complete script, use [Seed Audio](../models/bytedance/seed-audio/1.5/video-dubbing.md) to generate a new audio track timed to the video. To translate the original dialogue into another language, see [ElevenLabs Dubbing](../models/elevenlabs/dubbing.md).

## Inspect inputs locally

Run from the repository root. On Windows you can replace `python3` with `py -3`. These examples read the local snapshot without uploading media.

```sh
python3 examples/python/import_catalog.py --search "image to video" --type video --limit 3
python3 examples/python/import_catalog.py --show sandbase/image-to-prompt --json
python3 examples/python/import_catalog.py --show sandbase/video-to-prompt --json
```

Look at `input_schema.properties`. Some endpoints accept alternative fields. An empty required list does not guarantee that an empty request is valid.

- For image prompts, supply `image_url` for a public HTTPS image or `image` for a Base64 JPEG, PNG or WebP or a data URL up to 1.5 MB.
- For video prompts, `video_url` takes a public HTTPS MP4, MOV or WebM up to 20 MB. Only the first 60 seconds are read. See the record for the `video` and `frames` alternatives.

## Transcribe a recording or read text aloud?

Run these commands from the repository root to check the inputs without uploading audio or generating speech.

```sh
python3 examples/python/import_catalog.py --show cohere/transcribe --json
python3 examples/python/import_catalog.py --show alibaba/qwen-audio-3-tts --json
```

Check `input_schema.required`. For meeting transcripts, [Cohere Transcribe](../models/cohere/transcribe.md) requires `audio` and accepts formats including MP3 and WAV. For narration, [Qwen Audio 3 TTS](../models/alibaba/qwen-audio-3-tts.md) requires `text`. Both run asynchronously. Obtain permission before processing meeting recordings and keep private audio off public links.

## What does a 30-minute transcript cost?

In the transcription entry above, check `pricing.model`. If it is `formula`, read `pricing.formula` before using the reference price.

In this catalog snapshot, `cohere/transcribe` rounds audio duration up to whole seconds at USD 0.25 per hour. With a known duration of 30 minutes, the estimate is `1800 × 0.25 ÷ 3600 = USD 0.125`. Multiplying the USD 0.004167 reference price by the file count would ignore duration.

This formula uses 600 seconds when duration is unavailable. Before processing a batch, verify the live formula and the duration of each recording.

## Before sending a request

Use authorized media. Keep private links and signed download URLs off public pages. Check `pricing` and `modes` before running the model examples. Live calls may incur charges. If an asynchronous request returns a job ID, use it to check progress instead of resubmitting.

Web results can expand as descriptions load after names and tags. To reproduce a teammate’s search, follow the [offline catalog guide](offline-catalog.md) and compare snapshot timestamps.
