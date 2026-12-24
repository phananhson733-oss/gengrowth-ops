---
title: 调研 · 具体剧名题为什么引用 HDrama 和 dramamaximus
date: 2026-11-27
from: 马博洋
对应方案: 2026-11-27-方案-GEO体系v2.0-给彪哥.md 第五节"下一步"、第六节第 17–19 项
---

# 调研 · 具体剧名题为什么引用 HDrama 和 dramamaximus

## 一句话

两家的剧页把用户的原问题直接写成了页面上的问答：**"Where can I watch [剧名]?""Can I watch [剧名] for free?""How many episodes does [剧名] have?"**，并且用 FAQPage 结构化数据标注；标题也直接回答"在哪看"。我们的剧页信息其实更全，但问答写成了"Where to watch"这种不带剧名的泛标题，没有 FAQPage 结构化数据，BL 剧也没有打上 BL 相关标签。

---

## 对比范围

第一轮测试里我们 0 次被引用的三部 MoboReels BL 剧，加上我们 2/2 被引用的 The Mermaid's Tear 作对照：

| 剧 | 测试中 2 次都引用了 | 我们的剧页 |
|---|---|---|
| Fated to Three Alphas Their Only Mate | HDrama 等 | 可索引，在 sitemap |
| Star Alpha's Fated Is That Omega He Humiliated! | HDrama、dramamaximus 等 | 可索引，在 sitemap |
| Daytime Instructor, Nighttime Stepbrother | dramamaximus 等 | **noindex**（第六节第 1 项） |

11/27 抓取了三方的剧页源码（HDrama 有 Cloudflare 人机验证，用浏览器打开）。

---

## 逐项对比（以 Fated to Three Alphas 为例，另外两部结构相同）

| | HDrama | dramamaximus | ShortsBinge |
|---|---|---|---|
| 页面标题 | …**Watch All 52 Episodes Free** \| HDrama | …**Full Series in English** \| Dramamaximus | Fated to Three Alphas Their Only Mate \| ShortsBinge |
| meta description | 剧情简介 | 剧情简介 + "**52 episodes · Full short drama series, all episodes free to start**" | 只有剧情简介第一句 |
| 问答的写法 | **5 个带剧名的问题**：How many episodes does [剧名] have? / **Where can I watch [剧名] online free?** / What genre… / Does it have subtitles? / Where can I start watching… | **3 个带剧名的问题**：How many episodes… / **Where can I watch [剧名] full episodes?** / **Can I watch [剧名] for free?** | 3 个不带剧名的泛标题：Where to watch / How many episodes are there? / Is it complete? |
| FAQPage 结构化数据 | ✅ | ✅ | ❌ 没有 |
| 其他结构化数据 | TVSeries（numberOfEpisodes） | TVSeries、VideoObject（含 WatchAction、uploadDate 11/17） | TVSeries、TVEpisode、VideoObject（uploadDate 11/20） |
| "在哪看"的回答 | "streaming free in HD on HDrama… no account or download required" | "on Dramamaximus, on your phone or computer, without downloading an app" | "Episodes 1–7 are free to watch on ShortsBinge; the rest continue in the MoboReels app"，**没写"浏览器里看、不用装 App、不用注册"** |
| 题材标签 | （推荐区都是同类 ABO/BL 剧） | **BL、Love triangle、Forced love、ABO Universe** | **只有 Love Triangle**（Star Alpha 是 Werewolf、Fantasy；Daytime Instructor 是 Taboo、Police）。**三部 BL 剧都没有 BL 标签** |
| 正文字数 | — | 约 570 词 | 约 890 词（其中一大段是两遍"Episode N (continues in the app)"列表） |

---

## 结论

1. **问答的写法是最可能的原因。** ChatGPT 联网时搜的就是"where can I watch Fated to Three Alphas"。对手页面上有一模一样的问句和直接的回答，并且用 FAQPage 标注；我们页面上是"Where to watch"，问句里没有剧名。我们的信息其实更准确（写明了免费到第几集、剩下的去哪看），只是没有写成用户的问法。
2. **标题和描述没有回答"在哪看"。** 对手的标题都带"Watch""Full Series"这类词，我们的标题只有剧名。
3. **BL 剧没有 BL 标签。** 用户问"omegaverse BL short dramas"时，我们这三部剧的页面上没有 BL、Omegaverse、ABO 这样的标签，只能靠正文碰上。这也影响 B 类"按剧情找"的问题。
4. **上线时间可能也有影响，但证据弱。** dramamaximus 的 VideoObject 写的 uploadDate 是 11/17，我们的是 11/20。这个字段不一定等于页面上线时间，只作参考。要确认还得看服务器日志里 OAI-SearchBot 首次来的时间（方案第七节）。
5. **不能照抄的部分。** HDrama 写的是"All 52 Episodes Free"。这部剧在 MoboReels 只免费 7 集，它说的"全集免费"很可能是没有授权的。dramamaximus 是付费订阅站。我们照抄结构，但内容必须如实写"免费看第 1–7 集，其余去 MoboReels App"，**不能写全集免费**（方案第九节）。

---

## 对 The Mermaid's Tear 的对照

我们在这部剧上 2/2 被引用，但页面结构和那三部一样（同样是泛标题问答、没有 FAQPage）。差别在于：上站更早；W47 有大量 ChatGPT 落地，说明已经被收录、被读过。所以第 1 条结论（问答写法）也不是唯一原因，**收录时间同样重要**。改动上线后用复测验证：三部新剧的提及率能不能从 0 涨上来。

---

## 其他事项的处理

| 事项 | 原因 | 怎么办 |
|---|---|---|
| 竞品前 10 个站的流量量级 | 11/27 决定先跳过 | — |
| 在 App 里核对剧页的免费集数（方案第 5 项） | 不用做：片源由版权方提供，免费集数和平台一致（11/27 确认） | — |
| 第一轮测试的出口地区 | 已补记：美国 | — |
