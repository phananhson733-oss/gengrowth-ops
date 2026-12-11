---
title: 需求 · 首页增加 BL 攻略和 Net Short 攻略入口（给彪哥）
date: 2026-11-29
from: 马博洋
to: 彪哥
status: 待评估，希望本周上线
---

# 需求 · 首页增加 BL 攻略和 Net Short 攻略入口

## 一句话

首页给 `/best-short-dramas/bl-short-dramas/` 和 `/best-short-dramas/net-short-dramas/` 各加一个入口。目的是让 Google 从首页就能发现这两个页面，这两个页面 11/29 已手动请求编入索引，GSC 里仍显示"未检测到引荐来源网页"。

## 现状（11/29 实测）

- 首页 HTML 里没有这两个页面的链接（0 条）。
- 它们都在 `/best-short-dramas/` 总览页上（各 1 条），首页链到这个总览页 4 次，也就是从首页要点两下。
- 首页已有"分类货架"：Billionaire、Mafia、Werewolf、Revenge 四个，每个货架标题后面有"See all N ›"，链到对应专题页。
- 两个页面都在 `pages-en.xml` 里，返回 200，robots 是 index, follow。

## 要求

1. **BL**：首页加一个 BL 货架（和 Mafia 货架同样的样式），标题 "BL Short Dramas"，"See all N ›" 链到 `/best-short-dramas/bl-short-dramas/`。货架里放的剧用 BL 合集的剧；合集目前只有 12 部，如果放不满，先用 BL 攻略页里已有的剧页链接。
2. **Net Short**：首页加一个指向 `/best-short-dramas/net-short-dramas/` 的入口。它是平台攻略，不是题材，不适合做货架，建议放在首页已有的攻略或"Watch guides"位置，用文字链接，锚文本写 "Net Short Drama: Full Guide"。
3. 两个链接都要是正文区域的普通 `<a href>`，不要只在页脚，也不要用 JS 点击跳转。
4. 其他语言首页不用动。

## 验收

- `curl https://shortsbinge.com/ | grep -c 'href="/best-short-dramas/bl-short-dramas/"'` ≥ 1
- `curl https://shortsbinge.com/ | grep -c 'href="/best-short-dramas/net-short-dramas/"'` ≥ 1
- 首页卡片 `#play` 的行为不受影响。

## 备注

首页链接不是"收录"的充分条件。这两个页面的网址检查 11/29 都是"Google 无法识别此网址"，手动请求已提交，之后每周一、周四复查。
