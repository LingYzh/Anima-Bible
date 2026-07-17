---
title: 架构与组件
status: draft
last_verified: 2026-07-18
---


# 架构与组件

## 已知事实

- 上游模型树指向 `nvidia/Cosmos-Predict2-2B-Text2Image`；
- 官方运行文件包括 Anima diffusion model、Qwen 3 0.6B text encoder 和 Qwen Image VAE；
- 模型接受 Tag、Caption 和混合输入。

## 待补全

- Backbone 的精确网络结构；
- 文本序列长度、分词和位置编码行为；
- 条件注入位置；
- 不同分辨率训练分布；
- Aesthetic 与 Turbo 的训练 / 合并过程。

在没有源码或作者说明时，不将推断写成架构事实。
