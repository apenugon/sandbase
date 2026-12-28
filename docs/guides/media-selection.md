# Choose a text-to-image, image-to-video or prompt extraction API

[简体中文](media-selection.zh-CN.md) · [Project home](../../README.md) · [Image models](../INDEX.md#image) · [Video models](../INDEX.md#video)

Start with the asset you have and the output you need. For example, animate a product photo with an image-to-video model. To reuse a description of the lighting or composition, extract a prompt instead.

| Starting point | Goal | Where to look |
|---|---|---|
| Written description | Generate an image | [Text to image](https://sandbaseai.github.io/cli/catalog/#filters=q=text-to-image) |
| Product photo | Generate a clip | [Image to video](https://sandbaseai.github.io/cli/catalog/#filters=q=image-to-video) |
| Small image | Increase resolution | [Image upscaling](../models/bytedance/seedvr/upscale/image.md) · [Compare image super-resolution models](https://sandbaseai.github.io/cli/catalog/#filters=q=image%20super%20resolution) |
| Picture or clip | Extract a written prompt | [Image to prompt](../models/sandbase/image-to-prompt.md) · [Video to prompt](../models/sandbase/video-to-prompt.md) |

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

## Before sending a request

Use authorized media. Keep private links and signed download URLs off public pages. Check `pricing` and `modes` before running the model examples. Live calls may incur charges. If an asynchronous request returns a job ID, use it to check progress instead of resubmitting.

Web results can expand as descriptions load after names and tags. To reproduce a teammate’s search, follow the [offline catalog guide](offline-catalog.md) and compare snapshot timestamps.
