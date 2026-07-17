# Anima Bible — All in One

> 自动生成，请勿直接编辑。


---

# Anima Bible

这是一本围绕 Anima 的**可验证、可重复、可维护**的中文技术参考书。

## 当前已确认的官方基线

- Anima 是 CircleStone Labs 与 Comfy Org 合作开发的 2B 参数文生图模型，主要面向动漫、角色、插画和其他非写实艺术内容。
- 官方仓库当前区分 Anima-Base、Anima-Aesthetic 与 Anima-Turbo。
- Base / 常规版本的官方基线为 512²–1536²、30–50 steps、CFG 4–5；Turbo 建议 CFG 1、8–12 steps。
- 模型原生支持 ComfyUI，使用 Qwen 3 0.6B 文本编码器文件与 Qwen Image VAE 文件。
- Prompt 训练数据包含 Danbooru 风格 Tag、自然语言 Caption 及两者组合。
- 官方模型卡标注非商业许可证；商业与衍生使用必须复核最新许可证。

以上只是起点。所有章节会继续区分“官方说明”“可重复实验”“社区经验”和“待验证假设”。

## 建议阅读路线

1. [模型概览](01-model/index.md)
2. [混合 Prompt](02-prompting/hybrid-prompt.md)
3. [最小 ComfyUI 工作流](08-comfyui/minimal-workflow.md)
4. [Benchmark 规范](11-benchmarks/index.md)
5. [Prompt DSL](10-schema/index.md)


---

# 项目定位

## 包含

- 公开模型和工具的技术事实；
- 可重复的本地生成实验；
- Prompt、训练和工作流方法；
- 数据结构、自动化脚本与维护规范。

## 不包含

- 对模型或素材商业授权的替代性法律意见；
- 无来源的“最佳参数”排行榜；
- 把艺术家姓名当作授权或认可；
- 未经核验的角色“官方 Tag”；
- 仅为追求篇幅而批量生成的空洞条目。


---

# 阅读与贡献

页面状态显示在 Front Matter 中。优先相信 `verified` 页面，但仍应查看其“适用版本”和“最后核验日期”。

需要更新内容时，先修改来源登记和声明表，再写正文；涉及输出表现时必须附实验记录。


---

# 术语表

| 术语 | 含义 |
|---|---|
| Tag | 以短标签描述主体、属性、风格或元数据的提示形式 |
| Caption | 以自然语言描述画面关系、动作、镜头和情境 |
| Checkpoint | 可直接用于推理的模型权重或整合版本 |
| LoRA | 低秩适配器，用较小权重注入角色、风格或概念 |
| Evidence level | 本项目对声明可信度和来源类型的分级 |
| Controlled experiment | 固定除一个变量外的参数进行对照生成 |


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


---

# 官方版本

| 版本 | 官方定位 | 推荐用途 | 初始设置 |
|---|---|---|---|
| Anima-Base | 未精修 base，灵活、多样、风格遵循强 | LoRA 训练、研究、最大可控性 | 30–50 steps，CFG 4–5 |
| Anima-Aesthetic | 提高一致性与默认美术质量 | 常规高质量生成 | 需单独实验；不建议机械套 score 标签 |
| Anima-Turbo | 蒸馏快速版，稳定但多样性下降 | 快速迭代、草图与批量探索 | CFG 1，8–12 steps |

!!! warning
    表中设置来自官方模型卡的当前版本。派生模型不得自动继承这些参数。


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


---

# 许可证与使用边界

官方模型卡标注 `circlestone-labs-non-commercial-license`，并说明模型作为 Cosmos-Predict2-2B-Text2Image 的衍生模型，在适用范围内还受 NVIDIA Open Model License Agreement 约束。模型卡给出了联系商业授权的方式。

## 仓库规则

- 每个 Checkpoint 和 LoRA 条目单独记录许可证；
- 不从 Base 的许可证推断派生模型一定相同；
- 不把“可下载”解释成“可商用”；
- 发布示例图片前记录所用模型、LoRA 和素材的许可状态；
- 许可证变化时保留历史快照和核验日期。

本页是技术信息整理，不构成法律意见。


---

# 已知限制

官方模型卡列出的主要限制：

- 不擅长写实 / 照片级生成；
- Prompt 过短或细节不足时可能生成不期望内容；
- 长文本渲染能力有限；
- Base 的默认风格较朴素、中性，通常需要 Artist 或 Quality 指引。

本项目还会用实验追踪：肢体、多人关系、复杂遮挡、长文本、精确空间关系和角色一致性。


---

# Prompt Bible

Anima 的核心不是在 Tag 和自然语言之间二选一，而是按目标使用：

- Tag：锚定身份、作品、艺术家、属性和元数据；
- Caption：描述动作、关系、空间、镜头、光照和叙事；
- 混合 Prompt：让 Tag 负责“是什么”，Caption 负责“如何呈现”。

这是一条工作假说与官方训练描述相吻合，但具体最佳比例必须通过实验确定。


---

# 混合 Prompt

```text
masterpiece, best quality, score_7, safe,
1girl,
frieren, sousou no frieren,
@artist-name,
long silver hair, green eyes, white dress,

A full-body fantasy illustration of the girl standing beside a crystal lake.
Warm sunset light passes through the trees, and a light breeze moves her hair.
The camera is at eye level, with a calm and spacious composition.
```

## 实验问题

- Tag 在前、Caption 在后是否总是更稳定？
- Caption 中重复 Tag 属性会增强还是冲突？
- 不同版本对句子长度和段落结构是否敏感？


---

# Tag 顺序

官方推荐分区顺序：

```text
[quality / meta / year / safety]
[1girl / 1boy / 1other ...]
[character]
[series]
[artist]
[general tags]
```

同一分区内部顺序可较自由。Tag 推荐使用小写和空格而非下划线；score 标签是例外。

这条规则是官方起点，而不是所有派生模型的绝对最优解。


---

# Quality、时间与 Meta 标签

## 官方列举

- 人类质量标签：`masterpiece`、`best quality`、`good quality`、`normal quality`、`low quality`、`worst quality`
- 分数标签：`score_9` 到 `score_1`
- 时间：`year 2025`、`newest`、`recent`、`mid`、`early`、`old`
- Meta：`highres`、`absurdres`、`anime screenshot`、`official art` 等
- 安全：`safe`、`sensitive`、`nsfw`、`explicit`

Anima-Aesthetic 已在高质量图像上微调并移除 Caption 中的质量标签，官方不建议机械加入 score 标签，以免过度推动默认风格。


---

# Artist 标签

官方要求艺术家标签使用 `@` 前缀，例如：

```text
@artist name
```

不加 `@` 时效果会明显减弱。

## 编写边界

本书描述的是模型对公开标签字符串的响应，不代表艺术家授权、认可或参与模型训练。每个 Artist 条目必须包含：标签拼写来源、适用模型版本、输出特征、失败模式和实验样本数。


---

# 自然语言 Caption

推荐从以下维度组织 1–5 句画面描述：

1. 主体与动作；
2. 主体之间的关系；
3. 场景与空间层次；
4. 光照、天气和材质；
5. 镜头、构图与情绪。

避免把 Caption 写成抽象愿望清单。优先写可见、可定位、可比较的画面事实。


---

# 权重与强调

官方模型卡说明 Prompt weighting 可用，但通常需要比 SDXL 更高的权重，例如：

```text
(chibi:2)
```

## 待实验

- 1.2、1.5、2.0、2.5 的响应曲线；
- Tag 与自然语言片段加权的差异；
- 高权重对画面灼烧、构图崩坏和属性泄漏的影响。


---

# 多角色

## 建议结构

- 先声明人数与角色身份；
- 每个角色单独描述稳定属性；
- Caption 明确左右、前后、动作对象和视线关系；
- 对照测试 Regional Prompt 或其他区域控制方案。

## 验收指标

身份串色、服装交换、肢体合并、位置错误、互动对象错误。


---

# Negative Prompt

官方推荐起点：

```text
worst quality, low quality, score_1, score_2, score_3,
artist name, blurry, jpeg artifacts, chromatic aberration
```

Negative Prompt 不应成为无限堆词区。每增加一项，都应记录它解决的问题和可能牺牲的表现。


---

# Prompt 模板

## 单角色插画

```text
[quality/meta/safety],
[subject count],
[character], [series],
[@artist],
[appearance], [clothing], [pose],

[subject and action sentence]
[environment and lighting sentence]
[camera and mood sentence]
```

## 原创角色

```text
masterpiece, best quality, safe, 1girl,
[visual tags],

An original anime character ...
```

更多模板应由真实案例反推，不以数量作为质量指标。


---

# Prompt 失败模式

| 现象 | 可能原因 | 验证方法 | 修复候选 |
|---|---|---|---|
| 属性被忽略 | Prompt 过长、冲突或权重不足 | 删除其他变量做 A/B | 提前、重复或加权 |
| 风格过度统一 | Quality / score / Artist 组合过强 | 去除单一变量 | 降权或改用 Base |
| 多人串色 | 描述未绑定角色 | 固定身份，分句描述 | 区域提示 / 重写关系 |
| 画面意外内容 | Prompt 太短或安全标签不足 | 补充细节和安全标签 | 使用正负安全提示 |


---

# 视觉词典

词典服务于“可预测生成”，而不是无限堆砌词汇。每个词条必须说明目标效果、适用版本、搭配、冲突和证据。


---

# 镜头与构图

本词典不只列单词。每条记录至少包含：词条、类别、视觉效果、适用场景、副作用、实验状态。

## 条目模板

| 字段 | 内容 |
|---|---|
| Prompt 词条 |  |
| 目标效果 |  |
| 适用版本 |  |
| 推荐搭配 |  |
| 常见副作用 |  |
| 实验编号 |  |
| 置信度 |  |


---

# 光照

本词典不只列单词。每条记录至少包含：词条、光源、方向、软硬、时间、材质影响、实验状态。

## 条目模板

| 字段 | 内容 |
|---|---|
| Prompt 词条 |  |
| 目标效果 |  |
| 适用版本 |  |
| 推荐搭配 |  |
| 常见副作用 |  |
| 实验编号 |  |
| 置信度 |  |


---

# 色彩

本词典不只列单词。每条记录至少包含：词条、色相、饱和度、对比、情绪、副作用。

## 条目模板

| 字段 | 内容 |
|---|---|
| Prompt 词条 |  |
| 目标效果 |  |
| 适用版本 |  |
| 推荐搭配 |  |
| 常见副作用 |  |
| 实验编号 |  |
| 置信度 |  |


---

# 材质

本词典不只列单词。每条记录至少包含：词条、表面、反射、透明度、湿润度、细节风险。

## 条目模板

| 字段 | 内容 |
|---|---|
| Prompt 词条 |  |
| 目标效果 |  |
| 适用版本 |  |
| 推荐搭配 |  |
| 常见副作用 |  |
| 实验编号 |  |
| 置信度 |  |


---

# 动作与姿势

本词典不只列单词。每条记录至少包含：词条、主体、动作阶段、镜头要求、肢体风险。

## 条目模板

| 字段 | 内容 |
|---|---|
| Prompt 词条 |  |
| 目标效果 |  |
| 适用版本 |  |
| 推荐搭配 |  |
| 常见副作用 |  |
| 实验编号 |  |
| 置信度 |  |


---

# 情绪与氛围

本词典不只列单词。每条记录至少包含：词条、可见线索、推荐光照、推荐色彩、抽象度。

## 条目模板

| 字段 | 内容 |
|---|---|
| Prompt 词条 |  |
| 目标效果 |  |
| 适用版本 |  |
| 推荐搭配 |  |
| 常见副作用 |  |
| 实验编号 |  |
| 置信度 |  |


---

# 场景

本词典不只列单词。每条记录至少包含：词条、空间类型、前中后景、天气、时间、角色尺度。

## 条目模板

| 字段 | 内容 |
|---|---|
| Prompt 词条 |  |
| 目标效果 |  |
| 适用版本 |  |
| 推荐搭配 |  |
| 常见副作用 |  |
| 实验编号 |  |
| 置信度 |  |


---

# Artist 百科

Artist 百科最终可扩展到数百条，但第一阶段只收录经过多种子测试的条目。

每条应记录：准确标签、别名、视觉特征、擅长题材、模型版本、推荐 Prompt、组合效果、失败模式、实验图和授权免责声明。


---

# `@artist-name`

| 字段 | 内容 |
|---|---|
| 状态 | stub / draft / verified |
| 标签拼写 | `@...` |
| 别名 |  |
| 适用模型 |  |
| 样本数 |  |
| 最后测试日期 |  |

## 观察到的视觉特征

## 擅长题材

## 推荐 Prompt

## 组合与冲突

## 失败模式

## 证据与实验

## 免责声明

这里记录模型行为，不代表艺术家授权或认可。


---

# Artist 组合实验

不默认建议多个 Artist 标签叠加。组合实验需要固定 Prompt、参数和种子，对风格融合、冲突、主导效应和画面退化进行记录。


---

# Character 百科

角色条目记录模型中的可调用身份与稳定属性，不冒充作品官方设定数据库。需要区分：模型认识的 Tag、作品事实、用户补充的外貌描述和 LoRA 触发词。


---

# Character Name

| 字段 | 内容 |
|---|---|
| 作品 |  |
| 模型 Tag |  |
| Series Tag |  |
| 外貌稳定度 |  |
| 服装稳定度 |  |
| 适用模型 |  |
| 推荐 LoRA |  |

## 基础 Prompt

## 外貌补全

## 常见服装

## 推荐 Artist / 风格

## 失败模式

## 实验记录


---

# 多角色关系

建立角色对时，应测试身份保持、左右位置、身高差、互动动作、视线和服装串色，而不是只验证“同框成功”。


---

# Checkpoint 数据库

每个模型条目必须绑定精确版本或文件名、发布日期、上游模型、许可证、推荐参数、Prompt 兼容、LoRA 兼容、显存需求、已知限制和来源。


---

# Anima 官方版本

## Base

最大灵活性、多样性和风格遵循；官方建议用 Base 训练 LoRA。

## Aesthetic

提升一致性与默认美术质量。质量 / score 标签策略与 Base 不同。

## Turbo

蒸馏快速版；官方建议 CFG 1、8–12 steps。速度和稳定性提高，但多样性降低。

## 官方常规基线

- 分辨率：512²–1536²；
- Steps：30–50；
- CFG：4–5；
- Sampler 候选：`er_sde`、`euler_a`、`dpmpp_2m_sde_gpu`、`euler`。


---

# AnimaYume

AnimaYume 模型卡将其描述为 Anima 的微调版本。

| 组件 / 设置 | 模型卡信息 |
|---|---|
| Text Encoder | Qwen-3-0.6b |
| VAE | Qwen Image VAE |
| Image Backbone | Fine-tuned Anima backbone |
| CFG | 4–7 |
| Steps | 25–40 |
| Sampler | Euler a + normal scheduler |
| License | CircleStone Labs non-commercial license |

仍需补充：精确版本历史、训练数据范围、Prompt 差异、LoRA 兼容性和横向实验。


---

# WAI-Anima

本页暂不写入未经核验的作者、版本、参数或“社区评价”。待定位当前官方发布页或作者模型卡后再补全。

## 待办

- [ ] 确认官方发布源与作者身份
- [ ] 记录精确版本和文件哈希
- [ ] 核验许可证与商业限制
- [ ] 核验推荐采样参数
- [ ] 与 Anima Base / Aesthetic 做控制变量对照
- [ ] 测试 Character / Style LoRA 兼容性


---

# Model Name / Version

| 字段 | 内容 |
|---|---|
| 发布者 |  |
| 官方来源 |  |
| 文件名 / Hash |  |
| 发布日期 |  |
| Base model |  |
| License |  |
| 推荐分辨率 |  |
| CFG / Steps |  |
| Sampler / Scheduler |  |
| Text encoder / VAE |  |
| LoRA compatibility |  |

## 目标与训练说明

## Prompt 行为

## 强项与限制

## 实验与来源


---

# LoRA Bible

目标不是泛讲 LoRA，而是建立可复现的 Anima 训练流程：数据选择、清洗、Caption、Bucket、Repeat、Rank、Alpha、Optimizer、学习率、验证集、发布与兼容测试。


---

# 数据集

本章将覆盖：数据来源、许可、去重、裁切、分辨率、标签分布、验证集和失败样本。

## 实验 / 记录模板

- 训练目标：
- 数据集版本：
- Base 文件：
- 配置文件：
- 验证 Prompt：
- 结论与置信度：


---

# Caption

本章将覆盖：Trigger、身份 Tag、稳定属性、可变属性、风格词、Tag dropout 与自然语言 Caption。

## 实验 / 记录模板

- 训练目标：
- 数据集版本：
- Base 文件：
- 配置文件：
- 验证 Prompt：
- 结论与置信度：


---

# 训练参数

本章将覆盖：Repeat、Epoch、Batch、Rank、Alpha、Optimizer、LR、Scheduler、精度、保存间隔。

## 实验 / 记录模板

- 训练目标：
- 数据集版本：
- Base 文件：
- 配置文件：
- 验证 Prompt：
- 结论与置信度：


---

# 角色 LoRA

本章将覆盖：身份保持、服装可变性、发色眼色、姿势泛化、多角色隔离。

## 实验 / 记录模板

- 训练目标：
- 数据集版本：
- Base 文件：
- 配置文件：
- 验证 Prompt：
- 结论与置信度：


---

# 风格 LoRA

本章将覆盖：风格强度、内容泄漏、Artist 标签交互、不同 Checkpoint 迁移。

## 实验 / 记录模板

- 训练目标：
- 数据集版本：
- Base 文件：
- 配置文件：
- 验证 Prompt：
- 结论与置信度：


---

# 测试与发布

本章将覆盖：固定验证集、参数矩阵、样图、元数据、许可证、版本和变更记录。

## 实验 / 记录模板

- 训练目标：
- 数据集版本：
- Base 文件：
- 配置文件：
- 验证 Prompt：
- 结论与置信度：


---

# ComfyUI Bible

Anima 官方模型卡提供可拖入 ComfyUI 的工作流图，并说明模型原生支持 ComfyUI。这里将从最小工作流开始，再逐步加入控制、修复和放大节点。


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


---

# Sampler 与 Scheduler

对 `er_sde`、`euler_a`、`dpmpp_2m_sde_gpu`、`euler` 做固定种子对比，并记录线条、颜色、纹理、稳定性和创造性。

## 记录字段

- ComfyUI 版本：
- 自定义节点及 commit：
- GPU / VRAM：
- 模型文件：
- 工作流文件：
- 可复现步骤：
- 已知问题：


---

# 高分辨率与放大

区分原生高分辨率、latent upscale、pixel upscale、二次采样与细节修复。

## 记录字段

- ComfyUI 版本：
- 自定义节点及 commit：
- GPU / VRAM：
- 模型文件：
- 工作流文件：
- 可复现步骤：
- 已知问题：


---

# 区域提示

记录节点实现、遮罩、角色绑定、重叠区和多角色串色。

## 记录字段

- ComfyUI 版本：
- 自定义节点及 commit：
- GPU / VRAM：
- 模型文件：
- 工作流文件：
- 可复现步骤：
- 已知问题：


---

# ControlNet 与参考图

核验 Anima 可用的控制模型、适配器和节点版本；不默认把 SDXL 方案写成兼容。

## 记录字段

- ComfyUI 版本：
- 自定义节点及 commit：
- GPU / VRAM：
- 模型文件：
- 工作流文件：
- 可复现步骤：
- 已知问题：


---

# Face Detailer

记录检测器、裁切范围、重绘强度、脸部风格漂移和多人误检。

## 记录字段

- ComfyUI 版本：
- 自定义节点及 commit：
- GPU / VRAM：
- 模型文件：
- 工作流文件：
- 可复现步骤：
- 已知问题：


---

# OOM 与故障排查

显存、精度、分辨率、Batch、模型卸载、节点冲突、版本和错误日志。

## 记录字段

- ComfyUI 版本：
- 自定义节点及 commit：
- GPU / VRAM：
- 模型文件：
- 工作流文件：
- 可复现步骤：
- 已知问题：


---

# AI 生产流程

```text
Brief → Schema → Prompt → Low-cost iteration → Selection
→ Controlled refinement → Upscale / Edit → QA → Delivery
→ Reusable dataset / experiment notes
```

每个阶段都应保留 Prompt、种子、模型、参数、工作流版本和修改记录。


---

# 从需求到 Prompt

把用户需求拆成不可变约束、可变探索项、视觉参考、输出规格和禁用项。


---

# 生成与筛选

先用 Turbo 或低成本设置探索，再对入选构图用 Aesthetic / Base 精修；选择标准应显式化。


---

# 修复与交付

区分重采样、局部重绘、参考图编辑、放大、色彩处理和最终 QA。


---

# 数据集回流

把优秀样例、失败样例、Prompt 和评分回流到实验库，而不是只保存成品图。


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


---

# 字段说明

Schema 以 `schemas/anima-prompt.schema.json` 为准。字段分为质量与安全、主体、Artist、场景、镜头、负面提示和编译选项。


---

# 编译规则

1. 按模型 profile 选择前缀；
2. 按官方 Tag 分区排序；
3. 对每个主体绑定身份和属性；
4. 把关系、场景、镜头和光照编译为自然语言 Caption；
5. 对重复、冲突和禁用词给出警告；
6. 同时输出人类可读 Prompt 与机器可追踪 metadata。


---

# 示例

示例文件：`schemas/examples/frieren-lake.yaml`。


---

# Benchmark 规范

## 最小控制变量

- 固定模型文件与 Hash；
- 固定 Text encoder / VAE；
- 固定工作流和节点版本；
- 固定分辨率、Steps、CFG、Sampler、Scheduler；
- 使用预先声明的种子列表；
- 每个结论至少覆盖多个种子；
- 原图和元数据不可丢失。

## 评分维度

Prompt 遵循、身份保持、构图、肢体、风格、多样性、文本、速度、显存、失败率。


---

# Prompt 遵循

测试属性、计数、空间关系、动作、颜色、镜头和否定约束。


---

# 角色一致性

测试跨姿势、服装、镜头、场景和种子的身份稳定度。


---

# 模型横评

比较 Anima 官方版本与派生模型时，分别使用“统一 Prompt”和“各模型最佳实践 Prompt”两条赛道。


---

# 来源登记

机器可读来源存放在 `research/sources.yaml`。正文优先引用官方模型卡、官方文档、代码仓库和论文；社区帖子只用于发现假设或补充体验。


---

# 事实与置信度

| 等级 | 定义 |
|---|---|
| A | 官方模型卡、官方代码、许可证原文或作者明确说明 |
| B | 可重复实验，附完整环境、Prompt、参数、种子和输出 |
| C | 多个独立社区来源一致，但尚无严格复现 |
| D | 单一社区观察或作者经验 |
| E | 假设、推断或待验证 |

置信度与来源等级不是一回事；即使是官方说明，也可能只适用于特定版本。


---

# 版本追踪

每次核验模型时记录：页面访问日期、模型版本、文件名、Hash、模型卡 commit、许可证、推荐参数和与上次相比的变化。


---

# 维护清单

## 每月

- [ ] 检查 Anima 官方模型卡和文件列表
- [ ] 检查许可证与推荐设置变化
- [ ] 检查主要派生模型版本
- [ ] 标记超过 90 天未核验的动态页面
- [ ] 运行链接与 Front Matter 验证

## 每个版本

- [ ] 更新 Changelog
- [ ] 生成 All-in-One
- [ ] 构建 MkDocs
- [ ] 归档实验和输出元数据
- [ ] 检查素材许可与敏感内容
