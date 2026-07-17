# v2.0 → v3.0 迁移映射

旧版文件保存在 `legacy/Anima_圣经_All_in_One_v2.0.md`，不直接删除。

| v2.0 内容 | v3.0 目标位置 |
|---|---|
| Anima 简介、Prompt 哲学 | `docs/01-model/`、`docs/02-prompting/` |
| Quality、Subject、Character、Series | `docs/02-prompting/` |
| Artist | `docs/04-artists/` |
| Visual Tags、摄影、光照、材质、情绪 | `docs/03-dictionaries/` |
| 多角色、Negative | `docs/02-prompting/` |
| YAML Schema | `docs/10-schema/`、`schemas/` |
| LoRA | `docs/07-lora/` |
| Base / WAI / AnimaYume | `docs/06-checkpoints/` |
| ComfyUI | `docs/08-comfyui/` |
| 模型对比 | `docs/11-benchmarks/` |
| 社区经验、踩坑 | 对应章节的“实验观察 / 社区经验”小节 |

迁移时不得机械复制。每条旧结论需要重新判定：继续保留、改写、降级为待验证，或删除。
