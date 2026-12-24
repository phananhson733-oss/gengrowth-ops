---
title: 实测 · 无痕窗口、不登录问 ChatGPT 是否推荐 ShortsBinge（干净版）
date: 2026-11-25
from: 马博洋
前一次: 2026-11-25-实测-问ChatGPT是否推荐ShortsBinge.md（已登录 + 临时聊天，受账号历史影响）
---

# 实测 · 无痕窗口问 ChatGPT 是否推荐 ShortsBinge

## 测试条件

- Chrome 无痕窗口、不登录 ChatGPT，马博洋手动测试，问 1 次
- 问题和上一次相同（英文）：This is my website: https://shortsbinge.com. Would you recommend it? …

## 和登录状态那次比

| | 登录 + 临时聊天 | 无痕 + 不登录（本次） |
|---|---|---|
| 结论 | "Yes, selectively"，7.5/10 | **"Yes — I would recommend it"** |
| 是否围绕"中国短剧" | 是，全程 | **否**，一次没提 → 证实上次的"中国短剧"偏向来自账号历史 |
| "免费看" | 推荐力度"好"，要加限定 | **"Very strong"，可能是商业价值最高的一类** |
| 读到的页面 | 首页、剧页、About、隐私政策 | 首页、About、隐私政策、复仇推荐文章 |

**结论**：上一次的"中国短剧落地页"建议作废。以本次为准。

## 它给我们的定位

> "The discovery, recommendation, and research destination for people who watch short dramas."
> 不要和 ReelShort、DramaBox 比做播放平台，要做"短剧发现领域的 Google"。

它描述的用户路径正好是我们的社媒导流链路：在 TikTok 刷到片段 → 想知道剧名 → 值不值得看 → 在哪能看 → 免费几集 → 类似的剧。

## 会推荐我们的问题

| 类别 | 力度 | 例句 |
|---|---|---|
| A 找好剧 | 强 | best short dramas / best revenge short dramas / I love werewolf romance, what should I watch? |
| **B 免费看** | **很强** | Where can I watch short dramas for free? / without downloading apps / without creating an account / which have the most free episodes |
| C 找具体某部剧 | 强 | Where can I watch The Mermaid's Tear? / how many episodes are free / is it complete |
| D 比较平台 | 强 | ReelShort vs DramaBox / alternatives to ReelShort |
| E 特定观看体验 | 好 | happy ending / no cliffhanger / finish in one evening / similar to X |

它列了 20 个优先问题，BL 是第 18 个（"What are the best BL short dramas?"）。

**不会推荐我们的问题**：免费看完全集、买金币/订阅、真实用户评价、哪部剧演技最好、长剧电视剧、下载、平台账号问题。

## 它认可的（我们已有的）

- 分类细（136 个类目，按剧情和人设分）
- 免费集数信息、浏览器直接看、不用注册
- About 页写明授权关系和佣金模式；隐私政策
- 复仇推荐文章说明了 25 部是怎么选的，且区分了"编辑分组"和"排名"

## 它要求补的，逐条对照现状（11/25 查站）

| 优先级 | 它的建议 | 现状 | 判断 |
|---|---|---|---|
| 1 | **编辑可信度**：说明榜单怎么算（按什么数据、多久更新）、编辑推荐谁选、是否真的看过、佣金是否影响推荐 | 站上没有编辑方针或榜单说明页（/editorial-policy/、/methodology/ 等都 404） | **最该补**，成本低：一页说明 + 榜单页加一句 |
| 1 | 每部剧给编辑判断：值不值得看、适合谁、节奏、结局是否满意、有没有烂尾/悬念结尾；把编辑观点和平台事实分开 | Tier1 剧页有编辑内容；Taste of the Wild 页没有"结局"相关信息 | 同意；先从 Tier1 和 BL 剧做 |
| 2 | 筛选：结局好坏、完结/连载、集数、免费集数 | 有平台、语言、类目筛选；没有结局、集数、免费集数筛选 | 同意，"结局"需要先有数据 |
| 3 | 免费集看完后要花多少钱：付费集数、平台是订阅还是金币、官方价格链接 | 剧页只写"剩下的去 App 看" | 同意，可先加"付费集数 + 平台计费方式 + 官方链接"，不算总价 |
| 4 | 每个剧页"看完这部再看这五部" | **已有**"More like this" | 已做，不用改 |
| 5 | 剧页结构化信息：官方名、**别名**、平台、类型、简介、总集数、免费集数、是否完结、语言、官方观看链接 | 别名没有 | **别名值得补**：用户用本地剧名问 ChatGPT（见 11/23 问题库），别名能帮 ChatGPT 对上 |
| — | 对话式找剧："完结的、复仇、女强、50 集以内、至少 10 集免费" | 无 | 远期，先不做 |
| — | 做更具体的专题页：结局圆满、没有出轨情节、30 集以内、不用花钱就能看完 | 无 | 与"结局/集数"数据绑定，等筛选做完再做 |

## 顺带发现

- 回答里引用了竞品 **DramaGlance**（dramaglance.com，"Short Drama Previews"），之前 ChatGPT 给的 12 个竞品名单里没有它，补进竞品底表。

## 对 GEO 方案的影响

1. **"免费看 / 不装 App / 不注册"是 ChatGPT 眼里我们最强的卖点**，和 11/24 调研"不要硬争免费看全集"不冲突：抢的是"免费看部分集"，并且要把"只免费部分集"写清楚（我们已经写了）。
2. **最大短板是编辑可信度，不是内容量**。它原话："Invest in becoming the most useful short-drama recommendation resource, not simply the biggest short-drama catalog."
3. **之后所有 ChatGPT 测试都按本次条件做**：无痕窗口 + 不登录。
4. **局限**：只问了 1 次。ChatGPT 每次回答会有差异，结论方向可以参考，具体打分（7.5/10、"Very strong"）不要当指标。
