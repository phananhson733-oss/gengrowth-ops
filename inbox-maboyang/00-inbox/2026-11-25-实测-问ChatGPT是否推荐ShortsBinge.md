---
title: 实测 · 直接问 ChatGPT 会不会推荐 ShortsBinge（英文）
date: 2026-11-25
from: 马博洋
方法来源: 哥飞 GEO 大会分享"直接这样问 ChatGPT"，见 2026-11-24-调研-GEO大会资料与ChatGPT追问对话.md
对话链接: https://chatgpt.com/c/6b0696cb-2d58-83e9-af1f-c6a2036d4b39（临时聊天，不保留）
后续: 无痕窗口、不登录的干净版见 2026-11-25-实测-无痕窗口问ChatGPT是否推荐ShortsBinge.md，以那份为准
---

# 实测 · 直接问 ChatGPT 会不会推荐 ShortsBinge

## 测试条件

- 时间：2026-11-25
- 环境：chatgpt.com，**已登录账号 + 临时聊天**（不是无痕窗口、不是未登录）
- 问题原文（英文，只问了 1 次）：

> This is my website: https://shortsbinge.com. Would you recommend it? What questions would users ask, and in what situations, for you to recommend it? If you would recommend it, why? If not, why not?

**⚠️ 结果受账号影响，要打折看**：回答里有两处明显带了账号的历史信息——
1. 它说"I previously evaluated ShortsBinge in October 2026"（我 10 月评估过你们），临时聊天本不该知道这件事；
2. 它从头到尾围绕"**Chinese** short dramas"回答，而问题里没提"Chinese"。

所以这是"这个账号视角下"的结论，不等于普通用户看到的。要得到干净结果，需要在 **Chrome 无痕窗口、不登录** 的状态下再问一次（这一步要人手动开，我的浏览器工具开不了无痕窗口）。

---

## ChatGPT 的结论

**"Yes, selectively, 7.5/10"**：会推荐，但有条件。推荐我们作为"**短剧发现平台 + 浏览器免费看部分集**"，不推荐作为"免费看完整剧集的地方"。

### 它会推荐我们的问题（按它给的推荐力度）

| 场景 | 例句 | 推荐力度 |
|---|---|---|
| 发现/找剧 | What are the best short dramas to watch? / good BL short dramas? | 高 |
| 找具体某部剧 | Where can I watch [title]? / How many episodes does X have? | 高 |
| 按剧情类型找 | short dramas about rejected mates / BL enemies-to-lovers | 很高 |
| 不装 App 看 | Where can I watch short dramas online without an app? | **最强之一** |
| 免费看 | Where can I watch short dramas for free? | 好，但要说明只免费部分集 |
| 比较平台 | ReelShort alternatives / ReelShort vs DramaBox | 好 |

### 它不会推荐我们的问题

- 免费看完某部剧的全部集数
- 只看中国剧 / 中国电视剧长剧 / 韩剧
- 下载短剧
- 某部剧的中文配音（要逐部核实）

### 它认可的优点

1. 按剧情类型、人设分类（Rejected Mate、Hidden Identity 等），符合用户"记得剧情、不记得剧名"的找剧方式
2. 剧页的免费集数信息有用（例：Rejecting My Five Female Mates 页，50 集、13 集免费、从哪集开始要去 ReelShort）
3. 编辑文章（How Many Episodes Are Free on ReelShort?、BL Short Dramas to Watch 等）
4. 多语言
5. **About 页的透明度**：写明了授权关系、片源存放、佣金模式、版权联系方式；隐私政策 11/23 更新。它说"比 10 月时更愿意推荐了"

### 它提的改进建议

| 建议 | 我的看法 |
|---|---|
| 定位一句话："Discover and Watch Short Dramas Online — Free Episodes, No App Required"；不要定位成"免费版 ReelShort" | 同意，和我们"测评/发现站"方向一致 |
| 每个剧页加来源标签、"免费集数最后核实日期"、播放问题反馈入口 | 同意，和 11/24 调研里"剧页缺授权说明、缺更新日期"对得上 |
| 说明热门榜单怎么算、编辑推荐怎么选 | 同意，属于信任信号 |
| 做"Chinese short dramas"系列落地页、给每部剧标制作国家/原声/字幕 | **存疑**：这条很可能是账号历史带出来的偏好，不是普通用户视角。先别采纳，等无痕测试 |
| 它打开第 1 集网址时只看到加载中的播放器，无法确认播放可用 | 第 1 集网址 11/20 起已 308 跳转到剧页，它抓到的可能是跳转前的缓存或客户端渲染壳。**可以让彪哥确认爬虫访问剧页时，播放器区域有没有可读的文字说明** |

---

## 对 GEO 方案的用处

1. **意图优先级有了 ChatGPT 自己的说法**，和 11/24 调研的判断一致：发现类、按剧情找剧、不装 App 看，是我们最该抢的问题；"免费看全集"不要硬争。BL 在它的高推荐场景里出现了三次。
2. **它这次读到了 About 页**，说明 About 页的授权说明是有效的信任信号；下一步是把这句话也放到剧页上。
3. **测试方法要改**：已登录的临时聊天仍然会带账号信息，后续正式测试必须用无痕窗口 + 不登录。11/23 那 5 次测试也是登录状态做的，同样要打折。
