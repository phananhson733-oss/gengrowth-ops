---
title: 需求 · SEO 技术修复（视频 Schema、Sitemap lastmod、剧页 hreflang）（给彪哥）
date: 2026-11-30
updated: 2026-12-01
from: 马博洋
to: 彪哥
status: 待评估
依据: 2026-12-01 线上 HTTP / Googlebot UA / gzip 传输体积与 HTML 结构实测；GSC 11/26 索引与视频报告
---

# 需求 · SEO 技术修复（视频 Schema、Sitemap lastmod、剧页 hreflang）

## 一句话

结合 11/30–12/01 两轮线上抓包与源码拆解，确认有 **3 项直接影响 Google 视频收录、重抓效率与多语言 SEO 的明确问题**，按优先级整理如下（其余非阻塞项已降级或剔除，避免分散开发精力）：

1. **P0（最紧急）**：修复剧页视频结构化数据（`VideoObject` / `TVEpisode`）两条硬错误（`/v/.../1.mp4` 后端返回 403 + `ep2+` 指向被 `robots.txt` 屏蔽的集页）。
2. **P1**：在需求一上线后，统一回写 `dramas-*.xml` 的 `lastmod`，触发 Google 重抓 11 月改版后的剧页。
3. **P2**：剧页 `<head>` 补齐多语言 `<link rel="alternate" hreflang="...">`（目前首页有 23 个，剧页 `<head>` 为 0 个）。

---

## 需求一（P0）：修复剧页视频结构化数据两条硬错误

### 现状（12/01 实测）
抽查剧页 `/drama/rejecting-my-five-female-mates-5bh6n65wqzuh/`（含 12 条 `TVEpisode` + 12 条 `VideoObject`）：
1. **`contentUrl` 由我们后端主动返回 403**：JSON-LD 里声明的 `https://shortsbinge.com/v/5bh6n65wqzuh/1.mp4` 等地址，使用 Chrome UA（带/不带 Referer）和 **Googlebot UA 实测均返回 HTTP 403**，响应头为 `x-served-by: vm`、`Cache-Control: no-store`、空响应体——**不是 Cloudflare 拦截，而是 VM 后端主动拒绝**。
2. **`TVEpisode.url` 指向被 `robots.txt` 屏蔽的路径**：第 1 集的 `url` 指向剧页自身（正确），但 `ep2`–`ep12` 的 `url` 全部指向 `/drama/.../episode/2/` 等路径；而 `robots.txt` 明确配置了 `Disallow: /drama/*/episode/`（仅放行 `/episode/1/`）。
3. **影响**：GSC 视频索引报告目前“视频不在观看页面上”达 **314 条**，已编入视频从 144 降至 99，上述两条硬错误是直接成因。

### 要求
1. **`contentUrl` 处理（二选一，请你定）**：
   - **方案 A（推荐）**：确认 `/v/{id}/{N}.mp4` 返回 403 是有意防盗链还是鉴权配置问题。如果可以放行 Googlebot 抓取（返回 200 或 302 到有效 mp4），则修复该路由，并顺手补上 `VideoObject.duration`。
   - **方案 B（快速止损）**：若出于防盗链/版权考虑不能对外暴露视频直链，**不要留着 403 的 `contentUrl`**——请改用 `embedUrl`（指向剧页）或直接移除无有效视频源的 `VideoObject`（注意：按 Google 规范，`VideoObject` 需至少包含 `contentUrl` 或 `embedUrl` 之一，单删 `contentUrl` 不补 `embedUrl` 会导致结构化数据不完整）。
2. **`TVEpisode.url` 修复**：
   - `ep2+` 不再指向被 `robots.txt` 屏蔽的 `/episode/N/` 路径（统一指向剧页自身，或仅对第 1 集输出 `VideoObject`）。
3. **`noindex` 剧页顺带排查**：
   - 若社媒新剧页带有 `googlebot: noindex`，建议同步不输出 `TVEpisode` / `VideoObject`，避免继续往 GSC 视频报告灌拒绝记录。

### 验收标准
- 抓取任意可索引剧页的 JSON-LD：
  - `TVEpisode.url` 中 `/episode/` 出现次数为 `0`；
  - 若采纳方案 A：Googlebot UA 请求 `contentUrl` 返回 `200` 或 `302`；若采纳方案 B：剧页中不再出现返回 403 的 `/v/.../*.mp4` 链接。

---

## 需求二（P1）：大改版后回写 `dramas-*.xml` 的 `lastmod`

### 现状（12/01 实测）
- `/sitemap/dramas-en-0.xml` 共 722 条（`/episode/` 确认为 0 条），但 **487 条（67%）的 `lastmod` 仍停留在 `2026-10-08` / `2026-10-09`**，仅 38 条更新到 `2026-11-20`。
- 11 月剧页经历了首屏播放器上线、付费集链接清理、第 1 集页 308 合并等实质性改版，但绝大多数剧页的 `lastmod` 未更新，Google 缺少重抓信号（目前“已抓取 - 尚未编入”涨至 1,905）。
- 注：`/sitemap/pages-en.xml` 中 92 篇攻略页均有 `lastmod`，其余 166 条为首页与 `/browse/` 动态聚合列表页，按 Google 规范列表页可不强求写 `lastmod`，本次无需硬补。

### 要求
- 在**需求一修复上线后**，对所有受改版影响的剧页统一回写真实的 `lastmod` 日期（不要无改动时伪造刷新，仅在模板/内容实质性变更时更新）。

### 验收标准
- 抽查 `/sitemap/dramas-en-0.xml`，改版涉及的剧页 `<lastmod>` 更新为本次上线日期。

---

## 需求三（P2）：剧页 `<head>` 补齐多语言 `hreflang`

### 现状（12/01 实测）
- 首页 `<head>` 里有 **23 个** `<link rel="alternate" hreflang="...">` 标签；
- 抽查剧页 `/drama/rejecting-my-five-female-mates-5bh6n65wqzuh/` 的 `<head>` 里 **`<link ... hreflang>` 为 0 个**（虽然页面正文/脚本里有语言切换链接，但 `<head>` 缺失标准 `hreflang` 声明）。
- 目前 ChatGPT 流量增量约六成来自非英语剧页（葡/阿/俄/法），补齐剧页 `<head>` 的 `hreflang`（仅输出该剧实际存在翻译版本的语言 + `x-default`）有助于国际搜索与 AI 爬虫准确匹配语种版本。

### 要求
- 在剧页 `<head>` 中为该剧已上线的各语言版本输出标准 `<link rel="alternate" hreflang="{lang}" href="{url}" />`（含自身语言和 `x-default`）。

### 验收标准
- 抓取多语言剧页 `<head>`，存在与该剧已上线语种一致的 `<link rel="alternate" hreflang=...>` 标签。

---

## 附：本次复核后剔除/降级的项（说明，暂不排期）

1. **HTML 体量瘦身（暂不列为 P1）**：12/01 实测 gzip 压缩后，**首页实际传输体积为 120 KB、剧页仅 72 KB**（未压缩 1.31 MB / 484 KB 主要是 Next.js App Router 的 SSR HTML + `__next_f` RSC payload 双份序列化，JSON-LD 仅占剧页 16.6 KB）。网络传输并非瓶颈，也不构成 TikTok 投流 1 秒跳出的主因。后续仅作为低优前端性能优化（减少首页首屏渲染卡片数以降低 DOM 解析开销），本次不占排期。
2. **干净 slug 301 兜底（暂不提）**：短剧重名率高且目前无外链流量打到无后缀 slug，ROI 低，暂不处理。
3. **已排除的外部审计误报**：首页 `Rank 5` 为标准无障碍 `sr-only` 写法非重复渲染 bug；剧页完整 HTML 中已有 `<video>` 标签。
