---
title: 最小工作流
status: verified
last_verified: 2026-07-18
---


# 最小工作流

## 模型文件位置

```text
ComfyUI/models/diffusion_models/anima-base-v1.0.safetensors
ComfyUI/models/text_encoders/qwen_3_06b_base.safetensors
ComfyUI/models/vae/qwen_image_vae.safetensors
```

## 逻辑流程

```text
Load Diffusion Model
        +
Load Text Encoder → Positive / Negative Encode
        +
Load VAE
        ↓
Empty Latent / Size
        ↓
Sampler
        ↓
VAE Decode
        ↓
Save Image
```

## Base 起始参数

- 分辨率：从 1024² 或目标长宽比开始，官方支持范围 512²–1536²；
- Steps：30–50；
- CFG：4–5；
- Sampler：先以 `er_sde` 或 `euler_a` 建立个人基线。
