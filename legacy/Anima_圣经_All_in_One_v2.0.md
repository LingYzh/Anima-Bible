# Anima AI 圣经（All in One）

> Version 2.0（2026）

> 本文档定位：长期维护的 Anima 全栈参考手册。

# 目录

1.  Anima 简介
2.  Prompt 核心理念
3.  Prompt 结构
4.  Quality 标签
5.  Subject / Character / Series
6.  艺术家 @artist
7.  Visual Tags
8.  自然语言 Caption
9.  多角色技巧
10. Negative Prompt
11. Prompt 模板
12. Prompt Schema（YAML/JSON 思路）
13. 艺术家风格速查
14. 摄影、镜头、光照、色彩、材质词库
15. 氛围词库
16. LoRA 使用策略
17. Base / WAI-Anima / AnimaYume 对比
18. ComfyUI 推荐参数
19. 常见踩坑
20. 与 Pony / Illustrious / FLUX / Krea2 对照
21. 社区最佳实践
22. 后续更新记录

------------------------------------------------------------------------

# 1. Anima 简介

Anima 是采用 LLM 文本理解（Qwen 系列 Text Encoder）的动漫生成底模。

核心思想：

-   Tag 锚定主体
-   Caption 描述画面
-   两者混合效果最佳

------------------------------------------------------------------------

# 2. Prompt 哲学

推荐顺序：

Quality → Subject → Character → Series → @Artist → Visual Tags → Caption

Tag 回答"是什么"，Caption 回答"发生了什么"。

------------------------------------------------------------------------

# 3. Prompt 模板

``` text
masterpiece,best quality,newest,safe,

1girl,

Frieren,
Sousou no Frieren,

@hiten,

long silver hair,
green eyes,
white dress,

A fantasy girl stands beside a crystal lake.
Warm sunset light shines through the forest.
The atmosphere feels peaceful and magical.
```

------------------------------------------------------------------------

# 4. Quality

推荐：

-   masterpiece
-   best quality
-   newest
-   very aesthetic
-   highres

插画：

-   illustration
-   anime coloring

写实：

-   photorealistic
-   cinematic

------------------------------------------------------------------------

# 5. Character / Series

角色名单独写。

作品单独写。

例如：

Frieren

Sousou no Frieren

------------------------------------------------------------------------

# 6. 艺术家

统一：

@artist

例如：

@hiten @kantoku @redjuice @Lack @ASK @Mika Pikazo @Anmi @Nardack
@fuzichoco @torino aqua

建议后续持续扩充。

------------------------------------------------------------------------

# 7. Visual Tags

头发：

long hair silver hair pink hair

眼睛：

green eyes blue eyes

动作：

standing walking smile looking at viewer

镜头：

portrait upper body full body close up

服饰：

dress armor kimono hoodie

------------------------------------------------------------------------

# 8. Caption

推荐 2\~5 句。

覆盖：

-   地点
-   光照
-   动作
-   情绪
-   镜头

------------------------------------------------------------------------

# 9. 多角色

逐一描述：

Frieren has long silver hair...

Fern has long purple hair...

------------------------------------------------------------------------

# 10. Negative

low quality worst quality bad anatomy watermark logo text

------------------------------------------------------------------------

# 11. YAML Schema

``` yaml
quality:
- masterpiece
subject:
- 1girl
character:
  name: Frieren
  series: Sousou no Frieren
artist:
- "@hiten"
appearance:
  hair: long silver hair
scene:
  lighting: sunset
  mood: peaceful
```

------------------------------------------------------------------------

# 12. 艺术家图鉴（精选）

  Artist         特点
  -------------- ----------------
  @hiten         柔和光影、少女
  @kantoku       校园、青春
  @redjuice      科幻、高细节
  @Lack          奇幻、厚涂
  @ASK           日式插画
  @Anmi          清爽少女
  @Nardack       梦幻柔光
  @Mika Pikazo   高饱和、设计感

------------------------------------------------------------------------

# 13. 摄影词库

Close-up portrait

Wide shot

Low angle

Eye level

Over shoulder

Dynamic composition

------------------------------------------------------------------------

# 14. 光照词库

Golden hour

Volumetric lighting

Moonlight

Back lighting

Studio lighting

Neon lighting

------------------------------------------------------------------------

# 15. 色彩/材质

Warm color palette

Cold color palette

Soft watercolor

Glossy metal

Transparent water

Wet hair

Glass reflection

------------------------------------------------------------------------

# 16. 情绪

Peaceful

Dreamlike

Melancholic

Fantasy

Epic

Cozy

Elegant

------------------------------------------------------------------------

# 17. LoRA

推荐：

Base/WAI

-   

Character LoRA

-   

少量 Style LoRA

避免叠加过多风格 LoRA。

------------------------------------------------------------------------

# 18. 底模比较

  模型        推荐
  ----------- -------------
  Base        学 Prompt
  WAI-Anima   日常创作
  AnimaYume   Prompt 实验

WAI 偏美术质量。

AnimaYume 更贴近官方行为。

------------------------------------------------------------------------

# 19. ComfyUI

推荐：

CFG：3\~6

Steps：20\~30

DPM++ 2M / SDE

Euler Beta（实验）

1024² 起步

长边建议 1344\~1536

------------------------------------------------------------------------

# 20. 与其他模型对比

Pony：Tag 为王

Illustrious：大量 Tag

Krea2：Caption

FLUX：Caption

Anima：Tag + Caption

------------------------------------------------------------------------

# 21. 社区经验

✔ 不必堆几百个 Tag

✔ 自然语言越像 Image Caption 越好

✔ 艺术家统一 @artist

✔ Prompt 优先描述画面

✔ LoRA 数量宜少

------------------------------------------------------------------------

# 22. 后续维护建议

建议持续增加：

-   100+ 艺术家数据库
-   100+ 光照词
-   100+ 摄影词
-   100+ 氛围词
-   Prompt 案例库
-   WAI 新版本差异
-   新底模评测
-   ComfyUI 工作流
-   ControlNet/IPAdapter 实践
-   Regional Prompt
-   多人物构图
-   高分辨率流程
-   Flux/Krea/Qwen Prompt 对照

本手册建议作为长期维护文档持续更新。
