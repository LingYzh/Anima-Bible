---
title: 模型概览
status: verified
last_verified: 2026-07-18
---


# 模型概览

Anima 官方模型卡将其描述为 2B 参数的 text-to-image 模型，由 CircleStone Labs 与 Comfy Org 合作创建，重点面向动漫概念、角色、风格与其他非写实内容。模型卡明确指出它不擅长写实生成。

训练说明称使用数百万张动漫图像与约 80 万张非动漫艺术图像，未使用合成数据；动漫训练数据知识截止到 2025 年 9 月。

## 官方组件

- Diffusion model：Anima 权重；
- Text encoder：`qwen_3_06b_base.safetensors`；
- VAE：`qwen_image_vae.safetensors`；
- 运行入口：原生 ComfyUI 工作流。

## 待研究

- Cosmos-Predict2 上游架构和 Anima 微调层的准确边界；
- Text encoder 的 Tag / Caption 表征差异；
- Base、Aesthetic、Turbo 在风格多样性和 Prompt 遵循上的量化差异。
