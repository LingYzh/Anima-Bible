---
title: Anima Prompt DSL
status: draft
last_verified: 2026-07-18
---


# Anima Prompt DSL

DSL 目标：让人或语言模型先表达结构化意图，再由编译器按目标模型生成 Prompt。

```yaml
quality:
  tags: [masterpiece, best quality]
safety: safe
subjects:
  - count_tag: 1girl
    character:
      name: frieren
      series: sousou no frieren
    appearance: [long silver hair, green eyes]
artists: ['@hiten']
scene:
  action: standing beside a crystal lake
  lighting: warm sunset light
camera:
  shot: full body
  angle: eye level
```
