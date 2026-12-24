---
title: 需求 · GEO 保守提效（OAI/Bing 爬虫日志统计与剧页 FAQPage）（给彪哥）
date: 2026-12-07
from: 马博洋
to: 彪哥
status: 待评估
背景: W49 数据核实 ChatGPT 贡献了全站 65.5% 的去官方 App 点击、87.3% 的出单剧页点击，以及约 75%–85% 的真实 CPS 订单（22 单 / 流水 $109.68，其中非英语占 74%）。为确保不惊动、不损伤当前稳定增长的 Bing/ChatGPT 盘子，本次仅提 2 项零/极低风险动作；IndexNow 自动推送暂缓，待日志确认后再定。
依据: 2026-12-07 线上 EN/ES 剧页 FAQ 源码实测；W49 GA4 与 CPS 出单归因对照
---

# 需求 · GEO 保守提效（爬虫日志统计与剧页 FAQPage）

## 一句话

目前 ChatGPT + Bing 是全站唯一已跑通规模化出单的引擎，**核心原则是“先保盘、零风险摸底、小步验证”**。本次只提 2 项改动极小、不改 URL、不改排版的事项；Bing IndexNow 自动推送因担心误推影响 Bing 信任度，**本次暂不接入**，先看爬虫日志再决定。

| 优先级    | 事项                                          | 风险级别              | 目标                                             | 预计改动量    |
| ------ | ------------------------------------------- | ----------------- | ---------------------------------------------- | -------- |
| **P0** | 生产日志增加 `OAI-SearchBot` / `Bingbot` 抓取只读统计   | **零风险**（不改线上代码）   | 摸清 AI 与 Bing 真实抓取频率和语种分布                       | 很小（只读脚本） |
| **P1** | 剧页现有 FAQ 补 `FAQPage` JSON-LD + 问题标题带 `{剧名}` | **极低风险**（可先小范围灰度） | 提升剧页在 ChatGPT / Bing / Google 问答场景的精准引用率       | 很小（不改排版） |
| **暂缓** | Bing IndexNow 自动推送                          | 中低风险（防误推降信任）      | 先由运营手动在 Bing 后台提交新攻略；等日志证实新剧抓取确实滞后再评估是否仅对新攻略接入 | 本次不做     |

---

## 一、P0（零风险）：生产日志增加 `OAI-SearchBot` 与 `Bingbot` 抓取只读统计

### 背景
你上次回复提到生产机 `/var/log/shortsbinge/access.log` 保留约 14 天且已有 UA 与认证机器人列。目前我们能看到 ChatGPT 带来的会话和出单，但看不到 `OAI-SearchBot` 和 `Bingbot` 每天抓了多少页、主要抓哪些语种，以及新剧/新攻略上线后多久能被抓到。

### 要求
- 沿用你导出 `/api/attribution/landing/` 的只读脚本模式，增加一个按天汇总 `OAI-SearchBot` 与 `Bingbot`（顺带可列 `PerplexityBot`）的简单脚本，输出：
  1. 每日总抓取次数（按 HTTP 200 / 3xx / 4xx 拆）；
  2. 按语种前缀（`/` 英语、`/es/`、`/pt/`、`/ar/`、`/ro/` 等）与页面类型（`/drama/` vs `/best-short-dramas/` vs `/browse/`）的抓取占比。
- 不需要做前端页面，先跑一次近 7–14 天数据帮我们摸底即可（据此判断是否真的需要 IndexNow）。

---

## 二、P1（极低风险）：剧页现有 FAQ 补齐 `FAQPage` JSON-LD + 问题标题带 `{剧名}`

### 现状（12/07 线上实测）
抽查英语《The Mermaid's Tear》与西语《La lágrima de la sirena》剧页：
- 页面**已有**非常干净合规的 FAQ 问答（答案已严格按站内实际可播免费集数生成，无需改动答案逻辑）：
  - EN：`Where to watch` / `How many episodes are there?`
  - ES：`Dónde verlo` / `¿Cuántos episodios tiene?`
- 存在两处轻量可补缺口：
  1. **问题标题未带剧名**：全是泛词 `Where to watch` / `Dónde verlo`，而用户在 ChatGPT 提问和竞品（HDrama / dramamaximus）标题都是直接带剧名的 `Where can I watch {剧名}?`；
  2. **未输出 `FAQPage` JSON-LD**：抽查 4 个剧页（含试点剧、热门英语剧、西语剧），源码中 `FAQPage` 均为 `0`。

### 要求
1. **问题文案模板插入 `{title}`（22 语种按现有 i18n 模板插值，不改答案逻辑、不硬写 "free" 避免违反站内合规规则）**：
   - EN：`Where to watch` → **`Where can I watch {title}?`**；`How many episodes are there?` → **`How many episodes does {title} have?`**
   - ES：`Dónde verlo` → **`¿Dónde ver {title}?`**；`¿Cuántos episodios tiene?` → **`¿Cuántos episodios tiene {title}?`**
   - 其他语种按同样方式在现有 FAQ 提问模板中补入 `{title}` 变量。
2. **输出标准 `FAQPage` JSON-LD**：
   - 直接复用页面现有渲染的 FAQ 问答数组，在剧页 JSON-LD 中增加 `@type: "FAQPage"`（含 `mainEntity` 的 `Question` / `acceptedAnswer`），确保结构化数据文本与页面可见文本 100% 一致；
   - **灰度建议（可选）**：如求稳妥，可先在部分剧页（如新剧或单语种）观察 1 周确认无任何负面波动后再全量推开。

### 验收
- 抽查已上线剧页源码：
  - 页面 FAQ 问题标题包含完整剧名（如 `Where can I watch The Mermaid's Tear?`、`¿Dónde ver La lágrima de la sirena?`）；
  - `curl -s` 解析 JSON-LD 包含 `@type: "FAQPage"`，且问答条数与页面可见 FAQ 一致。
