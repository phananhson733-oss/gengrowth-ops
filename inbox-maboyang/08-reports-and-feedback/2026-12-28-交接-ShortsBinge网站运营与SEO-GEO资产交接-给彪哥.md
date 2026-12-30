---
title: 交接 · ShortsBinge 网站运营、技术 SEO/GEO 与外链资产交接（给彪哥）
project: shortsbinge
type: handover
status: final
owner: Ma Boyang
recipient: 彪哥
updated: 2026-12-28
---

# ShortsBinge 网站运营与 SEO/GEO 资产交接文档（给彪哥）

> **交接说明**：本文档汇总截至 **2026-12-28（W52 收口）** `shortsbinge.com` 的网站运营现状、已验证的技术 SEO/GEO 配置红线、待排期研发需求、站外品牌/外链资产清单、工作区文件索引及待验收事项，便于研发与后续网站接手人无缝衔接。

---

## 一、网站当前核心基线（截至 W52：2026-12-21 ~ 12-27）

| 平台 / 指标 | W52 实测数据 | 关键备注 |
|---|---|---|
| **GA4 全站大盘** | **15,070 活跃用户（+40.0%）** / **16,947 会话（+39.0%）** / **83.15% 互动率** / **8,613 `official_watch_click`（+39.3%）** | iOS 活跃用户回升至 6,647（占比 44.1%），美国、巴西、墨西哥、罗马尼亚全线增长。 |
| **AI Assistant (`chatgpt.com`)** | **5,151 会话（+16.6%，首次破 5K）** / **2,260 官方点击（+22.7%）** | **97.5% 的 GPT 流量与 98.8% 的点击落在单剧页 `/drama/`**，专题攻略页承接泛词与多语种蓝海入口。 |
| **GSC 自然搜索（12/21–27）** | **256 点击（+75.3%）** / 500 展示 / **CTR 51.2%** / **平均排名 3.6** | 6 张核心语种站点地图（含新提交的 `pages-ro.xml`）全部为「成功」。 |
| **GSC 索引池（截至 12/24）** | **已编入索引 248 页** / 已抓取未编入 2,590 / 已发现未编入 2,699 / Duplicate **0** | 详见下方技术 SEO 红线与超细 `/browse/` 瘦身需求。 |
| **Bing / 多 AI 搜索引擎** | Bing 收录 ~4,000；非品牌泛词自然前 5 命中 **4/6**；Copilot AI 命中 **2/6（均 #1）** | F6S 品牌档案上线 4 天即登顶品牌安全词 **Google AI Overview #1**。 |
| **网站 CPS 分成收益（W52）** | 马博洋默认账号账面 **\$90.37（42 单）**；逐剧 GA4 剥离社媒溢出（\$22.69）后，**硬证据纯 GPT/搜索稳定在 \$41.90（21 单）**，灰色/Direct 区 \$25.78（10 单） | 纯 GPT/搜索出单 **100% 为非英语长尾剧**（西/日/繁中/阿/葡/俄/土/波/罗）。 |

---

## 二、线上技术 SEO / GEO 红线（历史共识，切勿误改）

以下配置均已在 11/19–12/24 多次源码与日志实测中与研发对齐（参考 `08-reports-and-feedback/01-product-feedback/2026-12-03-回复-SEO修复与首页入口与数据口径对齐.md` 与 `01-review-audit/2026-12-24-体检-Google收录卡在253页的全站技术SEO深度诊断.md`），**后续迭代请严格保留**：

1. **双轨 `googlebot: noindex` 策略（不伤 Bing 与 ChatGPT）**
   - GSC 中显示的约 `11,484` 页 `noindex` 是研发刻意配置的 `<meta name="robots" content="index, follow"/>` + `<meta name="googlebot" content="noindex, follow"/>`。
   - **目的**：替 Google 精准控池，同时对 Bingbot 和 ChatGPT（`OAI-SearchBot`）保持 100% 放行。切勿改成全局 `robots: noindex`。
2. **`Allow: /drama/*/episode/1/` 与 308 跳转**
   - `robots.txt` 中 `Allow: /drama/*/episode/1/` 配合 `/episode/1/` 返回 HTTP `308` 跳转至对应 `/drama/` 主页，是 11/19 上线的权重转移方案（此前全站老搜索流量主要落在 `/episode/1/`）。
   - **红线**：不要删 `Allow: /drama/*/episode/1/`（否则 Google 抓不到跳转信号），也不要把 308 改回 200（避免信号反复）。
3. **`/v/` 视频路径放行规则**
   - `User-Agent: *` 对 `/v/` 放行是配合 Cloudflare 真 Googlebot 校验（真 Googlebot 302 到 mp4 用于视频索引，普通/伪造请求返回 403），保持现状即可。
4. **不可播剧页绝不写 `Free` / `gratis`**
   - 仅当剧页站内真实可播且 `freeEpisodes > 0` 时，才允许在 `<title>` 和 FAQ 中出现免费集数文案。
5. **URL 中的 `#play` 锚点**
   - 剧卡链接带的 `/drama/<slug>/#play` 属于浏览器片段，不进服务器日志和 GSC，无 SEO 风险；待 v1.2 首屏播放器上线时，记得在**服务端 HTML** 给播放器容器补上 `id="play"`，让点击直达播放器。

---

## 三、待研发排期的 3 项高杠杆需求（已整理完整文档）

完整需求文档路径：
`inbox-maboyang/08-reports-and-feedback/01-product-feedback/2026-12-24-需求-可播单剧页Title优化与超细分类页瘦身-给彪哥.md`

| 优先级 | 需求项 | 核心方案 | 预期收益 |
|---|---|---|---|
| **P0** | **可播单剧页动态 `<title>` + 补齐 `FAQPage` 第 3 题** | 当且仅当 `freeEpisodes > 0` 时，按语种输出 `{剧名}: {N} Free Episodes ({平台}) \| ShortsBinge`（不可播维持原样）；`FAQPage` 补第 3 题「免装 App 浏览器试看 + 第 N+1 集跳转官方平台」。 | 12/24 `FAQPage` 上线已让英语具体剧名从 0/10 破零至 1/5；加 `<title>` 后直接撬动占全站 GPT 97.5% 流量的 2,000+ 可播单剧页。 |
| **P1** | **超细 `/browse/` 标签页加 `googlebot: noindex` 瘦身** | 剧目 `< 5` 部的 `/browse/identities/*`、`story-beats/*`、`collections/*`、`genres/*` 沿用双轨 `googlebot: noindex, follow` 并移出对应 `pages-*.xml`；`robots.txt` `User-Agent: *` 补齐 `/*?dimension=`、`/browse/view/`、`/*/browse/view/`。 | 解决 GSC `已发现未编入` 2,699 页（抽检 15/15 均为无搜索量小语种超细标签）拖累全站收录的问题，且不影响 Bing/GPT。 |
| **P1** | **站内搜索补 `view_search_results` 埋点** | 搜索提交时上报 GA4 `view_search_results`（带 `search_term`、`results_count`、`page_locale`），并修复 `shortsbinge_search_result_click` 中 `drama_id` 为 `(not set)` 的问题。 | 近 14 天 `/search/` 有 3,646 人搜索但 **63% 搜完未点任何剧**，补齐后每周可导出「高频 0 结果缺片/译名清单」。 |

---

## 四、数据平台、付费外链库、工具订阅与站外品牌实体清单

### 1. 付费外链资源库与自动投放工具（优先交接）
- **付费外链资源库**：原存放在本地桌面「`自动外链库`」文件夹（交接前将同步上传至公司共享目录），内含 **9 份付费购买的外链库 CSV 表格**（覆盖 `blogs_basic` 及 `blogs_high_as` 高权重站资源，单份 ¥39.9，合计 ¥359.1 待报销，另附 1 份历史投放统计表 `blog_run_stats_2026-06-22_to_2026-06-28.csv`）。
- **自动投放工具**：Chrome 浏览器插件（配置页：`chrome-extension://glhphnigjffmhpobbkadknfilfokafib/options.html`），导入上述 CSV 资源库即可按规则执行自动外链投放。

### 2. 公司 SEO 工具与数据平台（不含密码，凭据另行合规交接）
| 工具 / 平台                         | 归属账号                                | 付费与状态                                   | 备注 / 交接提醒                                                          |
| ------------------------------- | ----------------------------------- | --------------------------------------- | ------------------------------------------------------------------ |
| **GA4 / Google Search Console** | 公司工作账号（`letty@gengrowth.ai` 关联）     | 免费                                      | 6 张核心语种站点地图（含 12/22 新增 `/sitemap/pages-ro.xml`）均为「成功」；需确认接手人管理员权限。 |
| **Bing Webmaster Tools**        | 公司工作账号                              | 免费                                      | 已接入 IndexNow，重登对应微软账号即可查看报表。                                       |
| **Ahrefs**                      | `growth@gengrowth.ai`（Letty 别名邮箱登录） | **月付费 \$129/月，暂停订阅**                    | **近期续费项**：请与王玲确认是否继续保留及切换登录接收人。                                    |
| **DataForSEO**                  | `growth@gengrowth.ai`（Letty 别名邮箱登录） | **按使用量付费（\$50，公司卡 `AIGenesis_L2`），订阅中** | 同上，需确认后续使用与余额监控人。                                                  |
| **Screaming Frog**              | `growth@gengrowth.ai`               | 暂未付费                                    | 免费版可用。                                                             |
| **X (`@GenGrowthAI`)**          | `social@gengrowth.ai`（Letty 别名邮箱登录） | 暂未付费（待付费状态）                             | 归属公司营销账号。                                                          |
| **Claude / Gemini**             | 马博洋个人账号                             | 无公司续费                                   | 个人订阅，不涉及公司费用与移交。                                                   |

### 3. 已铺设的站外品牌实体与免风控外链（均已实测生效）

> **账号归属特别说明**：以下 Substack、F6S、Indie Hackers、Pinterest 均为此前通过**马博洋个人 Google 账号**登录创建，按公司合规要求**不移交私人账号密码**；以下列出当前线上资产状态，并在第 4 节附完整**注册操作流程与防风控注意事项**，方便接手人使用公司邮箱无缝复刻或承接。

| 平台 | 线上 URL | 当前状态与成果 | 后续维护建议 |
|---|---|---|---|
| **Substack** | `https://yuitea.substack.com/` | 已发 2 篇行业深度长文（[第 2 篇](https://yuitea.substack.com/p/the-10-episode-rule-why-non-english) 12/24 上线）；**新站 `noindex` 观察期已正式解除**，**10 条可收录 `dofollow` 外链生效**。 | 每 2–3 周保持发 1 篇非硬广短剧行业观察，持续喂养品牌实体与高权外链。 |
| **F6S** | `https://www.f6s.com/shortsbinge` | 已上线；**仅 4 天即登顶品牌安全词 Google AI Overview #1 & 自然第 2**。 | 保持资料最新即可，无需频繁改动。 |
| **Indie Hackers** | `https://www.indiehackers.com/product/shortsbinge` | 产品页已上线并完成关联。 | 重大版本更新（如 v1.2 首屏播放器）可发一条 Milestone 动态。 |
| **Pinterest** | `https://www.pinterest.com/ShortsBinge/` | 专题板 `Vertical Short Drama Guides 2026` 已发 **6 张**多语种竖版海报（EN/ES/PT/AR），均直链站内攻略页。 | 每周可续发 2–3 张新攻略海报。 |
| **Crunchbase / SaaSHub / AlternativeTo** | 第一批已建档（详见 `03-content-briefs/2026-12-09-方案-首批外链与第三方口碑铺设实操包.md`） | 已完成首批基础实体铺设。 | 定期检查收录状态。 |
| **Trustpilot（待跟进）** | 待认领 | 尚未完成品牌认领，需使用 `shortsbinge.com` 官方域名邮箱接收验证码。 | **高优先级补齐**：第三方口碑词在 Google AIO 权重极高，认领后可补齐品牌信任度短板。 |

### 4. 外链/内容平台账号注册操作流程与防风控注意事项（供接手人用公司邮箱复刻/新建）
完整文案模板与逐平台实操包见：`03-content-briefs/2026-12-17-实操包-第二批免风控外链与第三方口碑铺设-Substack与IH与F6S与Pinterest.md`。核心踩坑与注意事项如下：
1. **Substack**：
   - 注册后先在后台 `Dashboard → Settings → Website / Basics` 补全简介与官网链接；
   - **防风控关键**：新号发第 1 篇时 Substack 会默认加 `noindex`（观察期），**千万不要发硬广/纯外链文章**；连续发满 **2 篇**有真实数据洞察的行业分析长文、并自然回复读者评论，即可自动解除 `noindex` 获得高质量 `dofollow` 外链。
2. **F6S**：
   - 创建时选择 **Company or Organization**（不要误点成 Accelerator）；
   - 标语（Tagline）限制 75 字符以内、差异化简介限制 140 字符以内，准确填入 `https://shortsbinge.com/` 与产品分类即可，收录极快（实测 4 天进 Google AIO #1）。
3. **Indie Hackers**：
   - 注册后点击创建 Product Page，补全产品名称、官网 URL、一句话定位与首个更新日志，即可形成稳定实体页。
4. **Pinterest**：
   - 建议切换为 Business 免费账号并认领官网域名；创建主题 Board（如 `Vertical Short Drama Guides 2026`），每张 Pin 用 **2:3 竖版高点击海报**、标题含核心长尾词、Destination Link 直接指向对应站内攻略页（不要全部指首页）。

---

## 五、近期上线内容资产与待验收节点（W53 可直接验收）

1. **待 12/29（周二）ChatGPT 游客模式复测验收**：
   - **英语单剧深度观看指南（12/25 上线，第 4 天复测）**：
     - `/best-short-dramas/rogue-hero-drunk-by-day-savior-by-night-where-to-watch-free/`（上线次日即出首访且停留 5m16s）
     - `/best-short-dramas/my-homeless-bride-is-the-mafia-queen-where-to-watch-free/`
   - **罗马尼亚语攻略（12/22–23 上线，第 6 天复测）**：
     - `/ro/best-short-dramas/cele-mai-bune-seriale-scurte-cu-mafioti-romana/`
     - `/ro/best-short-dramas/seriale-scurte-razbunare-identitate-ascunsa-romana/`
     - *(注：罗语总枢纽 `/ro/best-short-dramas/unde-vezi-seriale-scurte-subtitrate-romana-gratis/` 已于 12/25 提前跑进 ChatGPT 正文直链 #5！)*
2. **已完成回链补齐的旧总指南**：
   - 阿语旧总指南 `/ar/best-short-dramas/free-short-dramas-arabic-apps-guide/` 已补齐 4 条指向新攻略的回链并上线验证；
   - 英/西/葡旧 BL 总指南已完成回链补齐。

---

## 六、工作区目录索引（`inbox-maboyang/` 已于 12/24 全部清空归档）

`00-inbox/` 目前为 **0 积压**，所有现役与历史文档均已按 `README.md` 归位：

| 目录 | 存放内容 | 关键参考文件示例 |
|---|---|---|
| `01-review-audit/` | 全站技术 SEO 体检、ChatGPT/Bing/AIO 实测与验收报告 | `2026-12-24-体检-Google收录卡在253页的全站技术SEO深度诊断.md`、`2026-12-24-审计-单剧页GEO竞品拆解与英语具体剧名破零复测.md` |
| `02-keyword-research/` | 关键词集群、爆剧预警雷达方案与清单 | `2026-12-21-方案-ChatGPT爆剧预警雷达与社媒协同选剧机制.md` |
| `03-content-briefs/` | GEO 体系方案、外链实操包、写作提示词与封面规范 | `2026-11-27-方案-GEO体系v2.0-给彪哥.md`、`2026-12-17-实操包-第二批免风控外链与第三方口碑铺设-Substack与IH与F6S与Pinterest.md` |
| `05-blog/shortsbinge/` | 已上线及待发站内攻略、单剧指南、Substack 长文成稿 | 按日期命名的所有多语种攻略成稿 |
| `08-reports-and-feedback/01-product-feedback/` | 给研发的所有需求文档与历史对齐回复 | `2026-12-24-需求-可播单剧页Title优化与超细分类页瘦身-给彪哥.md`、`2026-12-03-回复-SEO修复与首页入口与数据口径对齐.md` |
| `08-reports-and-feedback/03-weekly-reports/` | W20–W52 完整周报 | `2026-12-21-weekly-w52.md` |
| `09-archive/` | 5–11 月历史草稿与已废弃旧件 | 仅作历史备查 |

---

## 七、网站端例行维护 SOP（给后续接手人）

1. **新攻略发布 4 步闭环**：
   - ① 上线前确保含「前 50 字直接给答案 + 真实免费集数表 + FAQPage + 至少 3 条站内剧页链接」；
   - ② 上线后在对应语种的旧总指南补回链（形成集群互链）；
   - ③ 到 GSC 提交对应语种 `pages-{lang}.xml` 并对新 URL 手动「请求编入索引」；
   - ④ 上线第 4–5 天用 **ChatGPT 无痕游客模式**复测核心非品牌泛词，记录命中与排名变化。
2. **每周四例行巡检**：看 GA4 渠道与 Top 剧页异动、看 GSC 收录曲线与异常排除桶、核对本周 CPS 分成收益与 GA4 单剧归因。
