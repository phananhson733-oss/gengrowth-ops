import json,re
from pathlib import Path
from collections import defaultdict,Counter
from decimal import Decimal,ROUND_HALF_UP
from datetime import datetime
from zoneinfo import ZoneInfo
P=Path(__file__).resolve().parent
S=json.loads((P/'分析汇总.json').read_text())
read=lambda n:[json.loads(l)for l in(P/(n+'.ndjson')).read_text().split('\n')if l.strip()]
D=lambda x:Decimal(str(x));f=lambda x:f'{int(x):,}'
m=lambda x:format(D(x).quantize(D('.01'),rounding=ROUND_HALF_UP),'.2f')
def norm(s):
 s=(s or '').strip();x=re.fullmatch(r'\[([^]]+)\]\([^)]+\)',s)
 return x.group(1)if x else s
lines=[]
def add(s=''):lines.append(s)
def table(h,rows):
 add('| '+' | '.join(h)+' |');add('| '+' | '.join('---'for _ in h)+' |')
 for row in rows:add('| '+' | '.join(str(x).replace('|','\\|').replace('\n',' ')for x in row)+' |')
 add()
posts=S['posts'];rev=S['revenue'];N=len(posts);V=S['plays'];rg=S['revenue_groups']
orders=sum(r['orders']for r in rg);amount=sum(D(r['amount'])for r in rg);share=sum(D(r['share'])for r in rg)
assets={norm(r['账号ID']):r for r in read('资产')};devices={r['record_id']:r['Device ID']for r in read('设备')}
def aggrev(fn):
 b=defaultdict(list)
 for r in rev:b[fn(r)].append(r)
 return [dict(key=k,rows=len(rr),orders=sum(r['订单数（单剧）']for r in rr),amount=sum(D(r['订单金额(USD)'])for r in rr),share=sum(D(r['分成收益'])for r in rr),owners=sorted({u['name']for r in rr for u in r['负责人']}))for k,rr in b.items()]
rday=aggrev(lambda r:r['日期'][:10]);rplat=aggrev(lambda r:'/'.join(r['剧场']));rdrama=aggrev(lambda r:('/'.join(r['剧场']),r['出单剧名（仅统计出单）'].strip()))
status=aggrev(lambda r:'表内标注“日新增（已核实）”'if r['出单统计口径']==['日新增（已核实）']else'未填出单统计口径')
business=defaultdict(list)
for r in rev:business[(r['日期'][:10],'/'.join(u['name']for u in r['负责人']),'/'.join(r['剧场']),r['出单剧名（仅统计出单）'].strip())].append(r)
repeat={k:rr for k,rr in business.items()if len(rr)>1}
exact=Counter((r['日期'],str(r['负责人']),str(r['剧场']),r['出单剧名（仅统计出单）'].strip(),r['订单数（单剧）'],r['订单金额(USD)'])for r in rev)
assert all(v==1 for v in exact.values())
inc=defaultdict(int)
for r in read('分账号日增'):
 if '2026-10-26'<=r['日期'][:10]<'2026-11-02' and r['新增播放量']is not None:inc[r['负责人']]+=r['新增播放量']
# 日报是按日期文本和负责人计算的汇总行，同一日同一人可能有重复行。
dailyrows=defaultdict(list)
for r in read('日报'):
 if '2026-10-26'<=r['日期'][:10]<'2026-11-02':dailyrows[(r['日期'][:10],tuple(x['id']for x in r['运营人员']))].append(r)
metrics=['帖子数','播放量','订单金额','实际收益'];daily_duplicates=[];rd=defaultdict(lambda:defaultdict(Decimal));rd_raw=defaultdict(Decimal)
for k,rr in dailyrows.items():
 assert all(all(x[t]==rr[0][t]for t in metrics)for x in rr),k
 if len(rr)>1:daily_duplicates.append(rr)
 name='/'.join(x['name']for x in rr[0]['运营人员'])
 for t in metrics:
  rd[name][t]+=D(rr[0][t]or'0');rd_raw[t]+=sum(D(x[t]or'0')for x in rr)
assert len({r['Post ID']for r in posts})==N
assert all(r['播放量']is not None and r['播放量']>=0 for r in posts)
assert all(r['发布时间'].endswith('+08:00')for r in posts)
assert all(r['订单数（单剧）']is not None and r['订单金额(USD)']is not None and r['分成收益']is not None for r in rev)
assert all(r['币种']in [['USD'],['CNY']]for r in rev)
for gg in S['groups'].values():assert sum(g['posts']for g in gg)==N and sum(g['plays']for g in gg)==V
for g in S['groups']['owner']:assert rd[g['key']]['帖子数']==g['posts']and rd[g['key']]['播放量']==g['plays']
for g in rg:
 assert abs(rd[g['owner']]['订单金额']-D(g['amount']))<D('.000001')
 assert rd[g['owner']]['实际收益']==D(g['share'])
assert all(x['新增播放量']==x['account_sum']for x in S['daily_increment'])
assert len(S['daily_increment'])==7 and sum(inc.values())==sum(x['新增播放量']for x in S['daily_increment'])
assert sum(x['pub_matches']==0 for x in posts)==0
assert len({r['record_id']for r in rev})==len(rev)
sm={r['record_id']:r for r in read('出单汇总')}
for r in rev:
 for link in r['关联出单短剧汇总']:
  assert link['id']in sm
  assert r['record_id']in{x['id']for x in sm[link['id']]['关联CPS出单明细']}
ms=[json.loads((P/(r[0]+'.manifest.json')).read_text())for r in json.loads((P/'读取配置.json').read_text())]
assert all(not r['has_more']for r in ms)
for name in ['采集','发布','分账号日增']:
 chunks=[json.loads(p.read_text())for p in P.glob(name+'-*.manifest.json')]
 assert len({x['rev']for x in chunks})==1
 assert all(x['query_context']==chunks[0]['query_context']for x in chunks)
first=min(x['read_at']for x in ms);last=max(x['read_at']for x in ms)
chi=datetime.fromisoformat(first).astimezone(ZoneInfo('America/Chicago'))
add('# 短剧运营周报｜2026.10.26–11.01')
add('\nPengman 个人草稿 · Markdown 数据版。统计范围沿用北京时间：10/26 00:00–11/1 23:59:59，共 7 天。')
add(f'\n飞书读取时间：北京时间 2026/11/2 {first[11:19]}–{last[11:19]}（芝加哥时间 {chi:%Y/%m/%d %H:%M} 起）。发布、日增和 CPS 日期字段均已有 11/1 的记录；有记录不等于全部视频、收入都已补齐。')
add(f'\n> **本期 28 个账号 ID 有发布记录，共 {f(N)} 条视频，日均 {N/7:.1f} 条；这些新发视频截至最近采集时累计播放 {f(V)}（约 {V/10000:.2f} 万）。CPS 原表填报 {orders} 单，折合订单金额 ${m(amount)}，公式分成 ${m(share)}。**\n> 播放是本期新发视频的累计值，CPS 是按收益日期另行汇总，两者不是同一批视频的转化结果。176 单包含未填口径和疑似重复的记录；分成也不是已确认到账金额。')
add('\n## 一、先看重点（已核验的表内事实）\n')
add(f'- **播放集中在两个账号：**shirley5278789 为 1,303,383，drama.binge.ar 为 1,098,402，合计占团队 {2401785/V:.1%}。\n- **高璇与张凯风是主要播放来源：**高璇 2,039,961，张凯风 1,730,403；李建卓 180,009，彭满 55,780。\n- **CPS 公式分成最高为高璇 $352.56**，其次张凯风 $88.39。139 条收益明细中，51 条已在表内标注“日新增（已核实）”，其余 88 条口径未填。\n- **日报有重复汇总行：**11/1 的高璇、彭满、张凯风、马博洋各出现两行相同汇总。核对时每人每天只取一行，发布、播放和收益即可与本期明细对上；未修改飞书。\n')
add('## 二、各负责人的发布量和播放量\n')
table(['负责人（当前台账）','有发布的账号数','发布量','累计播放','播放占比','单条平均播放'],[[g['key'],len(g['accounts']),g['posts'],f(g['plays']),f"{g['plays']/V:.1%}",f(round(g['plays']/g['posts']))]for g in S['groups']['owner']]+[['合计',28,N,f(V),'100%',f(round(V/N))]])
add('负责人采用当前账号台账归属，尚未取得完整历史变更日期。**Phone-31 的 cedricto892335：台账写张凯风，资产表写彭满，本期 29 条／698 播放暂随台账计入张凯风，归属待确认。**Phone-32 仍有两表冲突，见账号备注。马博洋有 CPS 记录，当前发布数据未对应到其账号，不将其播放记为零。\n')
add('## 三、全部有发布记录的账号\n')
for owner in ['高璇','张凯风','李建卓','彭满']:
 add('### '+owner+'\n');rows=[]
 for g in S['groups']['account']:
  if owner not in g['owners']:continue
  ar=assets.get(g['key']);ds=[devices[x['id']]for x in ar['关联设备']if x['id']in devices]if ar else []
  if not ds:ds=sorted({p['device']for p in posts if p['account']==g['key']})
  ds=[('Phone-'+str(d).zfill(2))if str(d).isdigit()else str(d)for d in ds]
  rows.append([g['key'],'/'.join(ds),g['posts'],f(g['plays']),f(round(g['plays']/g['posts'])),f(g['max_play'])])
 table(['账号 ID','手机','发布量','累计播放','单条平均','最高单条'],rows)
add('Phone-32：发布链接和台账为 drama.binge.ar／张凯风，资产表仍为 vedalana7／高璇。本文按实际发布 ID 和台账分组，不把旧 ID 直接合并，也不凭当前资产归属改写历史绩效。shortsbinge.tw 在资产表为超链接文本，取其显示 ID 后与 Phone-34／李建卓一致。\n')
add('当前账号台账 29 行中，shortsbinge.drama 未找到本期采集视频，且台账负责人、手机为空；未计入 28 个有发布账号。“未采集到”不等于已经证明没有发过。\n')
add('## 四、每天发了多少\n')
table(['视频发布日期（北京）','发布量','这些视频截至采集时累计播放'],[[g['key'][5:],g['posts'],f(g['plays'])]for g in sorted(S['groups']['day'],key=lambda g:g['key'])]+[['合计',N,f(V)]])
add('这里按视频发布日期分组，**不是每天新增播放**。靠近周末的视频积累时间较短，且部分视频采集较旧，不能直接用 11/1 的累计播放判断当天内容效果。\n')
add('## 五、CPS 出单、订单金额与分成\n')
add('按手动收益明细的「日期」筛选本期，按记录 ID 各计一次。订单金额与分成分开列；同剧历史累计汇总不叠加到本期。\n')
table(['负责人','明细条数','填报订单数','折合订单金额 USD','公式分成 USD'],[[r['owner'],r['records'],r['orders'],m(r['amount']),m(r['share'])]for r in rg]+[['合计',len(rev),orders,m(amount),m(share)]])
add(f'金额原值合计 ${amount}；分成原值合计 ${share}，总计最后四舍五入。各人分成先按两位显示再相加为 $527.90，正式总额以原值加总后的 **$527.89** 为准。广告收益字段均为空，本次未另计广告收益。\n')
add('**币种：**138 条原币种为 USD，1 条为 CNY。彭满 10/31 的 DramaBox《Rough Ride with My F1 Rival》填报 1 单、¥23.56，飞书公式按 **6.7 CNY/USD** 折为 $3.51641791，公式分成 $2.461492537。本报告沿用这条表内固定折算规则；它不是本次查询的实时汇率。\n')
add('### 哪些已写明统计口径\n')
table(['明细状态','明细条数','填报订单数','折合订单金额 USD','公式分成 USD'],[[r['key'],r['rows'],r['orders'],m(r['amount']),m(r['share'])]for r in sorted(status,key=lambda r:r['key'])])
add('已标注的 51 条均为高璇的 MoboReels 单剧记录，合计 62 单、公式分成 $231.17。这里的“已核实”是**飞书字段的原有标注**，不代表本次已逐笔检查平台订单凭证或结算。其余 88 条、114 单仍未填出单统计口径。\n')
add('### 按平台看\n')
table(['平台','明细条数','填报订单数','折合订单金额 USD','公式分成 USD'],[[r['key'],r['rows'],r['orders'],m(r['amount']),m(r['share'])]for r in sorted(rplat,key=lambda r:-r['share'])])
add('分成使用各行当前公式结果，没有统一按 50% 重算。部分金额带较长小数，是否来自原始成交金额或由收益反推，记录未说明，不据此计算真实客单价。\n')
add('### 每日填报\n')
table(['收益日期（飞书字段）','明细条数','填报订单数','折合订单金额 USD','公式分成 USD'],[[r['key'][5:],r['rows'],r['orders'],m(r['amount']),m(r['share'])]for r in sorted(rday,key=lambda r:r['key'])]+[['合计',len(rev),orders,m(amount),m(share)]])
add('高璇、李建卓最新填报日期为 11/1；张凯风、马博洋、彭满为 10/31。后三人 11/1 未见记录，不能据此判断当天没有成交。原始平台后台日期是否统一换算为北京时间尚未验证，以上按飞书日期字段显示值统计。\n')
add('### 本期分成最高的 8 部剧\n')
table(['平台','剧名','负责人','填报单数','折合金额 USD','分成 USD'],[[r['key'][0],r['key'][1],'、'.join(r['owners']),r['orders'],m(r['amount']),m(r['share'])]for r in sorted(rdrama,key=lambda r:-r['share'])[:8]])
add('同平台、同剧名仅去掉首尾空白后汇总；不合并不同语种或仅名称相似的剧。收入按本期收益日期计，不能直接归因于本期新发视频。\n')
add('### 4 组多条填报，是否重复待确认\n')
table(['日期','负责人','平台 / 剧名','原表记录'],[[k[0][5:],k[1],k[2]+' / '+k[3],'；'.join(str(r['订单数（单剧）'])+' 单 / $'+m(r['订单金额(USD)'])for r in rr)]for k,rr in repeat.items()])
add('这些记录金额不同，当前全部保留，没有擅自删减。没有发现日期、负责人、平台、剧名、单数、金额全部相同的重复行；但没有逐单订单 ID，仍无法排除同一批订单被累计更新或重复填报。**176 单是原表填报合计，不是已确认的 176 个独立付费订单。**\n')
add('139 条明细中，56 条各关联 1 条「出单短剧数据汇总」，83 条未关联；未发现一条本期明细关联多个汇总。本文直接统计手动明细，避免漏掉未关联记录，也不把历史汇总再次加入。结算状态、实际/预估收入属性尚未完整提供。\n')
add('## 六、新老视频的期间新增播放（另一个口径）\n')
add('以下读取「每日播放趋势」的新增字段，并逐日与分账号表加总核对，7 天一致。它们是实际采集间隔的已记录增量，源表均标注“部分覆盖”，不是把累计快照直接相加。\n')
rows=[]
for r in sorted(S['daily_increment'],key=lambda x:x['日期']):
 interval=re.search(r'快照批次 (.*?)；',r['说明']).group(1)
 rows.append([r['日期'][5:],f(r['新增播放量']),interval,r['缺失帖子数'],r['未纳入帖子数']])
table(['源表归档日期','已记录新增播放','实际快照区间（北京）','该批次缺失视频','未纳入视频'],rows+[['区间合计',f(sum(inc.values())),'10/26 00:01 → 11/2 00:13','不跨日相加','不跨日相加']])
table(['负责人（分账号日增字段）','该快照区间已记录新增播放'],[[k,f(v)]for k,v in sorted(inc.items(),key=lambda x:-x[1])]+[['合计',f(sum(inc.values()))]])
add('**5,066,212（约 506.62 万）是上述快照区间可纳入视频的已记录增量，不是完整自然周新增总量。**区间边界略跨出本周，且各批次存在缺失或未纳入视频，尤其 10/26 缺失 664 条、10/28 未纳入 376 条。没有按零补缺，也没有估算全量。缺失视频可能跨日重复出现，因此缺失数不跨日累加。\n')
add('Phone-31 的日增表同样暂按其源字段归属呈现，未依据当前资产表回填变更前后的负责人。\n')
add('## 七、头部视频与剧目播放\n')
table(['负责人 / 账号','发布日期','正式关联剧名','累计播放','视频'],[[r['owner']+' / '+r['account'],r['发布时间'][5:10],r['title'],f(r['播放量']),'[查看](https://www.tiktok.com/@'+r['account']+'/video/'+r['Post ID']+')']for r in S['top_posts'][:6]])
add('### 已关联剧目播放前 5 名\n')
table(['剧名','本期发布量','本期视频累计播放'],[[r['key'],r['posts'],f(r['plays'])]for r in S['groups']['drama']if r['key']!='未关联剧名'][:5])
add('764 条视频已有正式剧名关联；其余 5 条共 750 播放（约 0.02%）未关联，已计入账号及负责人总数，未计入具名剧目排名。本节未使用剧目历史累计播放冒充本期表现。\n')
add('## 八、数据核验与待确认项\n')
add('### 日报为什么不能直接整表相加\n')
table(['11/1 重复负责人','同日重复行数','每行发布量','每行播放','每行订单金额 USD','每行分成 USD'],[['/'.join(u['name']for u in rr[0]['运营人员']),len(rr),rr[0]['帖子数'],f(D(rr[0]['播放量'])),m(rr[0]['订单金额']),m(rr[0]['实际收益'])]for rr in daily_duplicates])
add(f'日报公式按“负责人＋日期文本”计算，以上同日两行的四项指标完全相同。若直接相加，本期日报会得到 {f(rd_raw["帖子数"])} 条、{f(rd_raw["播放量"])} 播放、订单金额 ${m(rd_raw["订单金额"])}、分成 ${m(rd_raw["实际收益"])}。核验时每组只取一份，结果恢复为 **769 条、4,006,153 播放、$935.81 金额和 $527.89 分成**，与明细一致（金额存在小于百万分之一美元的公式显示尾差）。这里只调整本地核验算法，没有删除或改动飞书行。\n')
add('### 数据覆盖与口径\n')
table(['项目','结果'],[
 ['视频完整性','769 个唯一 Post ID，无重复 ID、无空播放量，均为 short-drama，均有视频链接。所有本期采集视频能匹配发布记录，剧目关联无一视频多剧冲突。'],
 ['日期字段差异','按发布记录「实际发布时间」为 769 条，按登记「日期」为 728 条。本报告使用实际发布时间。'],
 ['最近采集时间','657 条截至北京时间 11/2 00:13:02；另外 112 条为较旧批次，其中 87 条截至 11/1 16:20:34，其余 25 条截至 10/27–11/1 更早批次。未将旧值推算成当前值。'],
 ['时间异常','本期未发现采集时间早于发布时间的记录。'],
 ['账号归属','当前台账分组；Phone-31、Phone-32 与资产表存在冲突，历史负责人变更日期待确认。'],
 ['CPS 准确性','139 个记录 ID 均唯一，4 组同日同人同剧多条记录待确认；51 条有日新增已核实标记，其余 88 条口径空白，未取得完整订单凭证及结算状态。'],
 ['无法推导的指标','不把新发视频累计播放与当周收入相除作为真实转化率；不把日增缺失部分估算成完整周总量。']])
add('所有日期筛选均为北京时间 2026/10/26 00:00（含）至 11/2 00:00（不含）。视频按 Post ID、收入按记录 ID 去重；日增空值不补零，广告收益空值不视为已证实零收入。台账和资产用于匹配当前 ID、设备、负责人，不推断历史变更。\n')
add('本版仅写已核验的表内事实和待确认项，不据此推断账号养号程度、内容质量或转化原因。\n')
add('### 数据来源\n')
labels={'采集':'采集数据','发布':'发布记录','账号':'账号台账','选剧':'选剧池（仅正式剧名关联）','收益':'CPS账号数据明细 手动版','出单汇总':'出单短剧数据汇总（关联校验）','日报':'运营日报汇总','日增':'每日播放趋势','分账号日增':'每日播放趋势-分账号','资产':'TikTok 资产表','设备':'设备与登录环境表'}
rows=[]
for x in ms:
 url=('https://gengrowth.feishu.cn/wiki/QCigwFYMCiuQu1k8q94cXy7PnZd?table='if x['name']in ['资产','设备']else'https://gengrowth.feishu.cn/base/OtnsbnRnwaLmnVsJByscTkFMntd?table=')+x['table_id']
 rows.append(['['+labels[x['name']]+']('+url+')',f(x['records_count']),x['rev'],'完整读取'])
table(['来源','读取全表行数（非本期）','数据版本','状态'],rows)
add('每张来源均读到 has_more=false；大表分页版本和查询范围一致，未用部分可见行推算全表。资产表时区配置为 America/Los_Angeles，本次只读其账号、设备及负责人，不按资产表日期切分本周。\n')
add('当前发行管理目录未见旧名称「每日剧场收益」「收益汇总表」及非手动版「CPS账号数据明细」，未取得这些旧入口的数据；以当前手动明细、出单短剧数据汇总和运营日报核对。未读取平台原始订单、结算凭证或完整负责人历史。本次只读飞书，报告保存在 Pengman 个人目录。\n')
add('## 附录：本期 139 条 CPS 明细\n')
add('金额为折合 USD；“标注核实”仅表示源表写明“日新增（已核实）”，“待填”表示口径未填；† 为上述 4 组可能重复的记录。金额和分成展示到美分，总额按原始小数加总。\n')
rows=[]
for r in sorted(rev,key=lambda r:(r['日期'],r['负责人'][0]['name'],'/'.join(r['剧场']),r['出单剧名（仅统计出单）'].strip(),r['record_id'])):
 k=(r['日期'][:10],'/'.join(x['name']for x in r['负责人']),'/'.join(r['剧场']),r['出单剧名（仅统计出单）'].strip())
 rows.append([r['日期'][5:10],k[1],k[2],k[3]+(' †'if k in repeat else''),r['订单数（单剧）'],m(r['订单金额(USD)']),m(r['分成收益']),'标注核实'if r['出单统计口径']else'待填'])
table(['收益日期','负责人','平台','剧名','填报单数','折合金额 USD','分成 USD','口径状态'],rows+[['合计','—','—','139 条明细',orders,m(amount),m(share),'—']])
out=P.parent/'2026-10-26至11-01-短剧运营周报.md';out.write_text('\n'.join(lines),encoding='utf-8')
audit={'videos':N,'plays':V,'active_ids':len(S['groups']['account']),'cps_rows':len(rev),'orders_reported':orders,'amount_usd_raw':str(amount),'share_usd_raw':str(share),'recorded_snapshot_increment':sum(inc.values()),'daily_duplicate_groups':[{'date':rr[0]['日期'][:10],'owner':rr[0]['运营人员'][0]['name'],'record_ids':[r['record_id']for r in rr]}for rr in daily_duplicates],'daily_matches_after_group_dedup':True,'cps_multirow_groups':len(repeat),'read_start':first,'read_end':last,'report_path':str(out)}
(P/'数据检查.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
print(json.dumps(audit,ensure_ascii=False,indent=2))
print('lines',len(out.read_text().splitlines()),'characters',len(out.read_text()))
