# 扩展批次审核清单 2026-12-05（热门项目追加（06 §2.9））

填写方法：
- 每个新域名的“条款：”填 `no_restriction`、`prohibits_automated_access` 或 `unclear`，后面可加说明。
- 每个项目的“决定：”填 `select`、`exclude <原因> <说明>`（原因用 exclusion_reason 的取值，如 `online_only`、`certificate`、`mba`、`out_of_scope`、`duplicate`、`not_admitting`、`other`）或 `backup`。
- “用时（分钟）：”填审核这个项目实际花的时间，可空。
- 补登页面的“决定：”填 `confirm` 或 `reject`。
- “我要加的学校：”写本组要补充点名的学校，Claude 再为它们准备提议。
- 没有填写的项不会改动。填完后运行 `gradprog registry apply-review <本文件>`。

## 先看：需要你决定的事项（Claude 整理）

**没有登记的候选（3 个）**
- Duke MIDS：学校 FAQ 写明 CIP 30.3001（Computational Science），不在目标 CIP 中；该代码在 DHS STEM 清单上。按 06 §2.9 不登记。
- UCLA MAS：已改名为 Master of Applied Statistics and Data Science；学校写明 CIP “27.0600”（应用统计系列），UCLA 在 candidates.csv 里只有 27.0501 和 27.0599 两行。按 06 §2.9 不登记。若要登记，可按 27.0599（IPEDS 里 UCLA 的 Statistics, Other，国际学生 18 人，最可能就是这个项目）登记，记为 inferred。
- NYU Stern MSBA：现为 MS in Business Analytics and AI，面向在职人士的一年制模块课程（6 次面授模块，其余线上），没有全日制在校版。Stern 的全日制选项是 MS in Data Analytics & Business Computing（纽约 + 上海），没有提议。

**改名（按新名称提议）**
- UC Berkeley MA Statistics → MA in Statistics and Data Science（MASDS）。
- UT Austin MSBA → MS in Business Analytics and AI（MSBAi），2026 年 8 月起；第一学期在夏季。

**二选一或同校重复**
- Yale：MA in Statistics 和 MS in Statistics and Data Science 共用一个申请流程，入学后可转，分成两个项目提议；只要一个的话另一个填 `exclude duplicate` 或 `backup`。
- UIUC：MS CS（thesis，只秋季）和 MCS（on-campus，秋季和春季，2027 秋起自负盈亏、学费单列）是两个独立的申请选项，都提议了。
- Columbia MA Mathematics of Finance（MAFN）：Columbia 的金融工程方向已有 MSFE（IEOR）。两个是不同的学位，照常提议，由你决定。

**CIP 依据弱的（推测）**
- Harvard DS：Harvard 没有 30.70 行，推测 11.0701，置信度低（另有 27.0501、14.0901 可能）。
- JHU MSE DS：推测 27.0501（应用数学与统计系主办）；UPenn MSE DATS：推测 11.0101（CIS 系主办）。
- UCLA MSBA、UCLA MFE、CMU Tepper MSBA、UCI MSBA：推测 52.1301。学校写明的只有 MIT MBAn、Emory MSBA、Georgia Tech MSA（都是 52.1399）。
- Columbia MAFN：推测 27.0502（Columbia 没有 27.0305 行）。

**入学季在夏季的**：Emory MSBA（7 月）、UCI MSBA（7 月底）、UT Austin MSBAi。

## 新域名条款

#### 域名 seas.harvard.edu
- 条款页：https://hwp.harvard.edu/terms-use
- Claude 初步判断：Could not read: 403 on WebFetch. Search snippets say Harvard Web Publishing terms bar high-volume automated access (robots/spiders); unclear if this site is covered; page footer has no terms link (only privacy/trademark/accessibility). Treat as possibly prohibits automated access.
- robots.txt：error（no）
条款：unclear Harvard Web Publishing 条款读不到（403），搜索摘要称禁止大量自动访问，适用范围不明；按标准判 unclear

#### 域名 gsas.harvard.edu
- 条款页：https://hwp.harvard.edu/terms-use
- Claude 初步判断：Same Harvard terms situation as seas.harvard.edu: no terms link found on page; HWP terms unreadable (403).
- robots.txt：error（no）
条款：unclear 同 seas.harvard.edu：Harvard 条款读不到，摘要称禁止大量自动访问

#### 域名 engineering.jhu.edu
- 条款页：未找到
- Claude 初步判断：No JHU site-wide website terms of use found via search; engineering.jhu.edu returns 403 to WebFetch so its footer could not be checked.
- robots.txt：error（no）
条款：unclear 站点 403，页脚和条款读不到

#### 域名 lsa.umich.edu
- 条款页：未找到
- Claude 初步判断：Could not read: lsa.umich.edu returns 403 to WebFetch; no umich.edu-wide website terms page found via search (only subsite terms).
- robots.txt：fetched（yes）
条款：unclear 站点 403，条款读不到

#### 域名 datascience.ucsd.edu
- 条款页：https://www.ucsd.edu/_about/legal/index.html
- Claude 初步判断：No explicit automated-access or scraping clause; reproduction/distribution needs permission except personal non-commercial home use.
- robots.txt：fetched（yes）
条款：unclear UCSD 条款只允许个人非商业使用（与已登记的 UCSD 域名一致）

#### 域名 dsi.brown.edu
- 条款页：https://policy.brown.edu/policy/copyright-ownership-and-use-policy
- Claude 初步判断：No website terms of use found; footer has only a copyright line; brown.edu/copyright redirects to an internal copyright-ownership policy that says nothing about automated access.
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 graduateprograms.brown.edu
- 条款页：https://policy.brown.edu/policy/copyright-ownership-and-use-policy
- Claude 初步判断：No website terms of use found; footer has only a copyright line; brown.edu/copyright redirects to an internal copyright-ownership policy that says nothing about automated access.
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 graduateschool.brown.edu
- 条款页：https://policy.brown.edu/policy/copyright-ownership-and-use-policy
- Claude 初步判断：No website terms of use found; footer has only a copyright line; brown.edu/copyright redirects to an internal copyright-ownership policy that says nothing about automated access.
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 sfs.brown.edu
- 条款页：https://policy.brown.edu/policy/copyright-ownership-and-use-policy
- Claude 初步判断：No website terms of use found; footer has only a copyright line; brown.edu/copyright redirects to an internal copyright-ownership policy that says nothing about automated access.
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 csweb.rice.edu
- 条款页：未找到
- Claude 初步判断：No website terms of use found; footer links only the privacy notice (www.rice.edu/privacy), which says nothing about automated access or reuse of content.
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 graduate.rice.edu
- 条款页：未找到
- Claude 初步判断：No website terms of use found; footer links only the privacy notice (www.rice.edu/privacy), which says nothing about automated access or reuse of content.
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 ga.rice.edu
- 条款页：未找到
- Claude 初步判断：No website terms of use found; footer links only the privacy notice (www.rice.edu/privacy), which says nothing about automated access or reuse of content.
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 dats.seas.upenn.edu
- 条款页：https://www.upenn.edu/about/disclaimer
- Claude 初步判断：General disclaimer only; nothing about automated access scraping or commercial use (refers to an acceptable-use policy not reproduced). Site footer has no legal links.
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.analytics.gatech.edu
- 条款页：https://www.gatech.edu/legal
- Claude 初步判断：Legal notice says nothing about automated access scraping or personal-use limits.
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.anderson.ucla.edu
- 条款页：https://www.ucla.edu/terms-of-use
- Claude 初步判断：Anderson copyright page links to UCLA terms of use; neither mentions automated access/scraping nor limits use to personal non-commercial (trademark reuse needs permission)
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.marshall.usc.edu
- 条款页：https://www.usc.edu/pages/usc-privacy-notice/
- Claude 初步判断：No terms-of-use page found in Marshall footer; only the USC privacy notice is linked and it says nothing about automated access or personal non-commercial use
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.mccombs.utexas.edu
- 条款页：https://www.utexas.edu/site-policies
- Claude 初步判断：McCombs footer has no terms page; UT Austin site policies page is silent on automated access/scraping and on non-commercial use
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 graduate.utexas.edu
- 条款页：https://www.utexas.edu/site-policies
- Claude 初步判断：UT Austin site policies page is silent on automated access/scraping and on non-commercial use
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 goizueta.emory.edu
- 条款页：https://goizueta.emory.edu/terms-conditions
- Claude 初步判断：Footer Terms & Conditions covers only SMS messaging; Emory copyright page gives DMCA info only; nothing on automated access or non-commercial use
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 statistics.stanford.edu
- 条款页：https://www.stanford.edu/site/terms/
- Claude 初步判断：Stanford-wide terms: no mention of automated access/scraping/robots; downloads limited to personal non-commercial use
- robots.txt：fetched（yes）
条款：unclear Stanford 条款限个人非商业使用

#### 域名 studentservices.stanford.edu
- 条款页：https://www.stanford.edu/site/terms/
- Claude 初步判断：Stanford-wide terms: no mention of automated access/scraping/robots; downloads limited to personal non-commercial use
- robots.txt：fetched（yes）
条款：unclear Stanford 条款限个人非商业使用

#### 域名 gradadmissions.stanford.edu
- 条款页：https://www.stanford.edu/site/terms/
- Claude 初步判断：Stanford-wide terms: no mention of automated access/scraping/robots; downloads limited to personal non-commercial use
- robots.txt：fetched（yes）
条款：unclear Stanford 条款限个人非商业使用

#### 域名 stat.uchicago.edu
- 条款页：未找到
- Claude 初步判断：No terms-of-use page found: stat.uchicago.edu footer has only a privacy notice link (which redirects to an intranet page); no uchicago.edu site-wide terms located
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 advancedscholars.uchicago.edu
- 条款页：未找到
- Claude 初步判断：No terms-of-use link in footer (privacy policy only); nothing found on automated access
- robots.txt：not_found（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 bursar.uchicago.edu
- 条款页：未找到
- Claude 初步判断：No terms-of-use link in footer; nothing found on automated access
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 statistics.yale.edu
- 条款页：未找到
- Claude 初步判断：Department and GSAS footers have only privacy policy and copyright line; no Yale site-wide website terms of use found (search shows only per-site terms elsewhere)
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 gsas.yale.edu
- 条款页：未找到
- Claude 初步判断：Department and GSAS footers have only privacy policy and copyright line; no Yale site-wide website terms of use found (search shows only per-site terms elsewhere)
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 statistics.berkeley.edu
- 条款页：未找到
- Claude 初步判断：No UC Berkeley campus-wide website terms of use found; footer has privacy/accessibility/nondiscrimination and copyright line only
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 registrar.berkeley.edu
- 条款页：未找到
- Claude 初步判断：No terms-of-use link in footer; nothing found on automated access
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 stat.duke.edu
- 条款页：未找到
- Claude 初步判断：No terms-of-use link in stat.duke.edu footer and no duke.edu site-wide website terms found
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 stat.uw.edu
- 条款页：https://www.washington.edu/online/terms/
- Claude 初步判断：UW online terms: no explicit scraping/robots ban or personal-use limit; forbids bypassing access controls and disproportionately large loads; scope is UW-published sites (not stated to cover every subdomain); stat.uw.edu footer not readable
- robots.txt：error（no）
条款：no_restriction UW 条款没有禁止自动访问或限个人使用；只禁止绕过访问控制和过大负载，我们不涉及

#### 域名 apply.grad.uw.edu
- 条款页：https://www.washington.edu/online/terms/
- Claude 初步判断：Same UW online terms as above (no explicit scraping ban; no bypassing access controls)
- robots.txt：fetched（yes）
条款：no_restriction 同 UW 条款

#### 域名 grad.uw.edu
- 条款页：https://www.washington.edu/online/terms/
- Claude 初步判断：Same UW online terms as above
- robots.txt：error（no）
条款：no_restriction 同 UW 条款

#### 域名 www.cs.stanford.edu
- 条款页：https://www.stanford.edu/site/terms/
- Claude 初步判断：Stanford terms grant a personal non-commercial use license; no mention of automated access or scraping
- robots.txt：fetched（yes）
条款：unclear Stanford 条款限个人非商业使用

#### 域名 siebelschool.illinois.edu
- 条款页：https://illinois.edu/copyright/
- Claude 初步判断：no terms-of-use link in footer; university copyright page https://illinois.edu/copyright/ could not be read (certificate error)
- robots.txt：fetched（yes）
条款：unclear Illinois 版权/条款页读不到（证书错误），无法判断

#### 域名 grad.illinois.edu
- 条款页：https://illinois.edu/copyright/
- Claude 初步判断：no terms-of-use link in footer; university copyright page https://illinois.edu/copyright/ could not be read (certificate error)
- robots.txt：fetched（yes）
条款：unclear Illinois 版权/条款页读不到（证书错误），无法判断

#### 域名 cse.engin.umich.edu
- 条款页：未找到
- Claude 初步判断：could not read: cse.engin.umich.edu returned 403 on WebFetch; Michigan Engineering sibling ece.engin.umich.edu is registered as no_restriction
- robots.txt：error（no）
条款：no_restriction 站点 403 读不到；同属 Michigan Engineering 的 ece.engin.umich.edu 已判 no_restriction，沿用

#### 域名 www.cs.ucla.edu
- 条款页：https://www.ucla.edu/terms-of-use
- Claude 初步判断：could not read cs.ucla.edu (certificate rejected); UCLA-wide terms page found no automated-access or non-commercial restriction
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 financialaid.ucla.edu
- 条款页：https://www.ucla.edu/terms-of-use
- Claude 初步判断：footer links UCLA Privacy & Terms of Use; no automated-access or non-commercial restriction found
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.cs.utexas.edu
- 条款页：https://www.utexas.edu/site-policies
- Claude 初步判断：site-policies index only; no statement on automated access scraping or commercial use found
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 onestop.utexas.edu
- 条款页：https://www.utexas.edu/site-policies
- Claude 初步判断：site-policies index only; no statement on automated access scraping or commercial use found
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.cs.jhu.edu
- 条款页：https://www.jhu.edu/university-policies/
- Claude 初步判断：no terms-of-use page found; footer links only privacy statement and copyright compliance policy
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 cs.brown.edu
- 条款页：https://www.brown.edu/about/administration/copyright/
- Claude 初步判断：no terms-of-use link in site footer; only university copyright policy found (not read); nothing on automated access seen
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.cs.umd.edu
- 条款页：https://umd.edu/privacy-notice
- Claude 初步判断：no terms-of-use link in footer (only privacy notice and accessibility); no statement on automated access found
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 gradschool.umd.edu
- 条款页：https://umd.edu/privacy-notice
- Claude 初步判断：no terms-of-use link in footer (only privacy notice and accessibility); no statement on automated access found (not fetched)
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 billpay.umd.edu
- 条款页：https://umd.edu/privacy-notice
- Claude 初步判断：footer has no terms link; copyright notice only; no statement on automated access found
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 ee.stanford.edu
- 条款页：https://www.stanford.edu/site/terms/
- Claude 初步判断：No mention of automated access/scraping; site material limited to personal non-commercial use, no redistribution
- robots.txt：fetched（yes）
条款：unclear Stanford 条款限个人非商业使用、不得再发布

#### 域名 eecs.berkeley.edu
- 条款页：https://eecs.berkeley.edu/copyright/
- Claude 初步判断：No mention of automated access/scraping; redistribution or commercial use prohibited without written permission
- robots.txt：fetched（yes）
条款：unclear 未经书面许可禁止再发布或商业使用

#### 域名 ece.illinois.edu
- 条款页：https://illinois.edu/copyright
- Claude 初步判断：Could not read: WebFetch certificate error on illinois.edu/copyright; ECE footer has no separate terms-of-use link
- robots.txt：fetched（yes）
条款：unclear Illinois 版权/条款页读不到（证书错误），无法判断

#### 域名 www.ee.ucla.edu
- 条款页：未找到
- Claude 初步判断：Could not read: WebFetch certificate rejected on www.ee.ucla.edu; no terms page found
- robots.txt：fetched（yes）
条款：no_restriction 站点证书错误读不到；UCLA 全校条款没有自动访问或非商业限制，沿用

#### 域名 engineering.purdue.edu
- 条款页：https://www.purdue.edu/home/disclaimer/
- Claude 初步判断：No terms of use page; site disclaimer only asserts copyright (all rights reserved), nothing on automated access or commercial use
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.purdue.edu
- 条款页：https://www.purdue.edu/home/disclaimer/
- Claude 初步判断：No terms of use page; disclaimer only asserts copyright, nothing on automated access or commercial use
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 bcf.princeton.edu
- 条款页：https://bcf.princeton.edu/privacy-policy/
- Claude 初步判断：No terms-of-use page in footer; only a privacy policy which says nothing about automated access or use restrictions
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 gradschool.princeton.edu
- 条款页：https://www.princeton.edu/content/copyright-infringement
- Claude 初步判断：Could not read: gradschool.princeton.edu and princeton.edu returned 403 on WebFetch; no university-wide terms page found via search
- robots.txt：fetched（yes）
条款：unclear 站点和 princeton.edu 均 403，条款读不到

#### 域名 mfe.baruch.cuny.edu
- 条款页：https://www.baruch.cuny.edu/web-site-privacy-policy/
- Claude 初步判断：Could not read site (TLS certificate error on WebFetch); Baruch footer has only a privacy policy which says nothing about automated access or use restrictions
- robots.txt：error（no）
条款：no_restriction 站点证书错误读不到；Baruch 页脚只有隐私政策，没有使用限制

#### 域名 adminfinance.baruch.cuny.edu
- 条款页：https://www.baruch.cuny.edu/web-site-privacy-policy/
- Claude 初步判断：No terms-of-use link in footer; only a privacy policy which says nothing about automated access or use restrictions
- robots.txt：error（no）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 finmath.uchicago.edu
- 条款页：https://grad.uchicago.edu/about-us/privacy-notice/
- Claude 初步判断：No terms-of-use link in footer; privacy notice link redirects to UChicago intranet; no restriction found
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 www.math.columbia.edu
- 条款页：未找到
- Claude 初步判断：No terms or privacy link in footer and no university-wide columbia.edu terms page found; nothing on automated access found
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

#### 域名 qcf.gatech.edu
- 条款页：https://www.gatech.edu/legal
- Claude 初步判断：Read: says nothing about automated access or scraping and no personal-use restriction
- robots.txt：fetched（yes）
条款：no_restriction 只有隐私、版权或免责声明，没有关于自动访问或个人非商业使用的限制

## 组 ds

名额 25，已选 4；本清单提议 8 个项目（点名 8，按排序 0）。

我要加的学校：Duke MIDS（Master in Interdisciplinary Data Science）：按学校写明的 CIP 30.3001 登记，display_group 为 ds（按 06 §2.8 点名登记，不受目标 CIP 限制）

### 点名

#### 项目 harvard-other-datascience — Harvard University — Master of Science in Data Science (SM)
- IPEDS：CIP 11.0701（Computer Science.），硕士授予 59，国际学生 17，STEM：是，工作表排名 230
- 显示方向：ds（按实际 CIP 登记，06 §2.8；CIP 来源：推测）
- 学位 / 授课 / 入学季：other SM / on_campus / fall；院系：John A. Paulson School of Engineering and Applied Sciences (SEAS); degree via Harvard Griffin GSAS
- 页面：
  - pg-0296 program_home（program）https://seas.harvard.edu/masters-data-science — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0297 admissions（program）https://seas.harvard.edu/masters-data-science/how-apply — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0298 deadlines（graduate_school）https://gsas.harvard.edu/programs-of-study/all/data-science — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0299 tuition（graduate_school）https://gsas.harvard.edu/apply/cost-attendance-2026-2027 — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0300 grad_school_intl（graduate_school）https://gsas.harvard.edu/apply/applying-degree-programs/english-proficiency — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred, low confidence: no official CIP source found (HIO points students to their I-20; no Harvard program-to-CIP list found) and 30.7001 is not among Harvard candidate rows. Chose 11.0701 because the SM is jointly led by CS and Statistics faculties; plausible alternatives 27.0501 or 14.0901. Owner should confirm. On campus at least three semesters; fall entry only (how-to-apply page). Online/Extension data science ALM is a different program. SEAS applications are filed through GSAS.
决定：select
用时（分钟）：

#### 项目 jhu-other-datascience — Johns Hopkins University — Master of Science in Engineering in Data Science (MSE)
- IPEDS：CIP 27.0501（Statistics, General.），硕士授予 135，国际学生 69，STEM：是，工作表排名 6
- 显示方向：ds（按实际 CIP 登记，06 §2.8；CIP 来源：推测）
- 学位 / 授课 / 入学季：other MSE / on_campus / fall;spring；院系：Applied Mathematics and Statistics, Whiting School of Engineering
- 页面：
  - pg-0301 program_home（department）https://engineering.jhu.edu/ams/academics/graduate-studies/masters-data-science/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0302 requirements（graduate_school）https://engineering.jhu.edu/admissions/graduate-admissions/full-time-programs/how-to-apply/general-application-requirements/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0303 deadlines（graduate_school）https://engineering.jhu.edu/admissions/graduate-admissions/full-time-programs/how-to-apply/application-deadlines — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0304 grad_school_intl（graduate_school）https://engineering.jhu.edu/admissions/graduate-admissions/full-time-programs/how-to-apply/international-students/english-proficiency-policy-test-waiver-eligibility — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：blocked: 403 on WebFetch for all engineering.jhu.edu pages; URLs taken from search results that clearly show official Whiting pages. Search snippets indicate full-time residential program with fall and spring deadlines and tuition shown on this page. CIP inferred: no JHU CIP list found; 30.7001 not among candidates; program is housed in Applied Math and Statistics so chose 27.0501 (alternatives 11.0101). Separate online part-time Data Science MS (Engineering for Professionals) is a different program - do not use its pages. e-catalogue.jhu.edu program page returned 503.
决定：select
用时（分钟）：

#### 项目 umich-ms-datascience — University of Michigan-Ann Arbor — Master of Science in Data Science
- IPEDS：CIP 30.7001（Data Science, General.），硕士授予 63，国际学生 56，STEM：是，工作表排名 10
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Statistics (LSA), Data Science Master's Program
- 页面：
  - pg-0305 program_home（department）https://lsa.umich.edu/stats/masters_students/mastersprograms/data-science-masters-program.html — robots yes，条款 not_checked，网址检查 error 403
  - pg-0306 admissions（department）https://lsa.umich.edu/stats/masters_students/prospective-masters-students/data-science-masters-application.html — robots yes，条款 not_checked，网址检查 error 403
  - pg-0245（已登记，沿用） grad_school_intl（graduate_school）https://rackham.umich.edu/admissions/applying/tests/ — robots yes，条款 unclear，网址检查 error 403
- 建议：人工保存（按目前检查结果）
- 提示：blocked: 403 on WebFetch for lsa.umich.edu and the Rackham program page; URLs from search results (search shows the prod.lsa.umich.edu mirror; canonical host used). Search snippets: fall admission only via Rackham application (program code 02279). CIP inferred: no official CIP source found; 30.7001 is the UMich ds candidate row and this is the Ann Arbor residential data science MS. Other UMich data-science-named programs (SPH MS Health Data Science; online Master of Applied Data Science at SI) are separate. Tuition page not registered: LSA/Rackham graduate full-term page on ro.umich.edu could not be confirmed (403).
决定：select
用时（分钟）：

#### 项目 ucsd-ms-datascience — University of California-San Diego — Master of Science in Data Science
- IPEDS：CIP 30.7001（Data Science, General.），硕士授予 73，国际学生 46，STEM：是，工作表排名 12
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Halicioglu Data Science Institute (HDSI)
- 页面：
  - pg-0307 program_home（department）https://datascience.ucsd.edu/graduate/ms-program/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0308 admissions（department）https://datascience.ucsd.edu/graduate/graduate-admissions/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0094（已登记，沿用） grad_school_intl（graduate_school）https://grad.ucsd.edu/admissions/requirements/international-students/english-proficiency.html — robots yes，条款 unclear，网址检查 ok 200
  - pg-0095（已登记，沿用） tuition（university）https://students.ucsd.edu/finances/fees/registration/2026-27/graduate.html — robots yes，条款 unclear，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: HDSI admissions page says the in-person MS is STEM designated but gives no CIP; ISEO page has no CIP list; 30.7001 is the UCSD ds candidate row. Fall entry only. The online Master of Data Science (omds) is a separate program.
决定：select
用时（分钟）：

#### 项目 brown-other-datascience — Brown University — Master of Science in Data Science (ScM)
- IPEDS：CIP 30.7001（Data Science, General.），硕士授予 45，国际学生 31，STEM：是，工作表排名 17
- 学位 / 授课 / 入学季：other ScM / on_campus / fall;spring；院系：Data Science Institute
- 页面：
  - pg-0309 program_home（department）https://dsi.brown.edu/academics/masters-programs/masters-data-science — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0310 admissions（program）https://dsi.brown.edu/academics/masters-programs/masters-data-science/apply — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0311 requirements（graduate_school）https://graduateprograms.brown.edu/graduate-program/data-science-scm — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0312 faq（program）https://dsi.brown.edu/academics/masters-programs/masters-data-science/faq — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0313 grad_school_intl（graduate_school）https://graduateschool.brown.edu/apply/international-applicants/language-proficiency-toefl-or-ielts — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0314 tuition（university）https://sfs.brown.edu/tuition-and-fees/graduate — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP school_stated: Brown Office of Institutional Research CIP list (https://oir.brown.edu/policies/browns-cip-codes) gives Data Science ScM = 30.7001 with STEM-eligible yes. Entirely in person; fall and spring intake (graduateprograms page and FAQ). The online ScM Data Science: Policy Governance & Society is a separate program (also 30.7001 but not STEM-eligible) - do not use its pages. A fifth-year option exists for Brown undergraduates.
决定：select
用时（分钟）：

#### 项目 rice-other-datascience — Rice University — Master of Data Science (MDS)
- IPEDS：CIP 30.7001（Data Science, General.），硕士授予 52，国际学生 27，STEM：是，工作表排名 20
- 学位 / 授课 / 入学季：other MDS / on_campus / fall；院系：Computer Science, George R. Brown School of Engineering
- 页面：
  - pg-0315 program_home（department）https://csweb.rice.edu/academics/graduate-programs/master-data-science — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0316 requirements（department）https://csweb.rice.edu/academics/graduate-programs/admission/graduate-program-application — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0317 grad_school_intl（graduate_school）https://graduate.rice.edu/admissions/language-proficiency-requirements — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0318 tuition（university）https://ga.rice.edu/graduate-students/student-services-organizations/tuition-fees-expenses/ — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：In-person full-time MDS, fall entry only, about three semesters; page has deadlines and FAQ section. CIP inferred: no Rice CIP source found; 30.7001 is the Rice ds candidate row. The Online MDS is a separate program (its pages under /online-mds must not be used). Note: csweb.rice.edu/pmds returned 403 and /professional-mds now serves the online MDS page.
决定：select
用时（分钟）：

#### 项目 upenn-other-datascience — University of Pennsylvania — Master of Science in Engineering in Data Science (MSE)
- IPEDS：CIP 11.0101（Computer and Information Sciences, General.），硕士授予 728，国际学生 261，STEM：是，工作表排名 32
- 显示方向：ds（按实际 CIP 登记，06 §2.8；CIP 来源：推测）
- 学位 / 授课 / 入学季：other MSE / on_campus / fall；院系：Computer and Information Science, School of Engineering and Applied Science
- 页面：
  - pg-0319 program_home（program）https://dats.seas.upenn.edu/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0083（已登记，沿用） requirements（graduate_school）https://gradadm.engineering.upenn.edu/how-to-apply/ — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0320 admissions（program）https://dats.seas.upenn.edu/admission-requirements/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0321 faq（program）https://dats.seas.upenn.edu/faqs/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0085（已登记，沿用） tuition（university）https://srfs.upenn.edu/costs-budgeting/seas — robots no，条款 no_restriction，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: FAQ says the MSE is a STEM degree but no CIP found; catalog.upenn.edu page 403; 30.7001 not among Penn candidates. Program is run within CIS so chose 11.0101 (alternative 11.0701). External applicants: fall only per SEAS master's timeline; DATS page lists spring matriculation only for internal transfer/dual/accelerated paths. Separate online MSE-DS (online.seas.upenn.edu) is a different program - do not use its pages.
决定：select
用时（分钟）：

#### 项目 gatech-ms-analytics — Georgia Institute of Technology-Main Campus — Master of Science in Analytics
- IPEDS：CIP 52.1399（Management Sciences and Quantitative Methods, Other.），硕士授予 1403，国际学生 457，STEM：是，工作表排名 6
- 显示方向：ds（按实际 CIP 登记，06 §2.8；CIP 来源：学校声明）
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Interdisciplinary (ISyE College of Computing and Scheller College of Business)
- 页面：
  - pg-0322 program_home（program）https://www.analytics.gatech.edu/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0323 admissions（program）https://www.analytics.gatech.edu/admissions — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0324 tuition（program）https://www.analytics.gatech.edu/admissions/tuition-and-funding — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0325 faq（program）https://www.analytics.gatech.edu/prospective-students/common-questions — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0271（已登记，沿用） grad_school_intl（graduate_school）https://grad.gatech.edu/english-proficiency — robots yes，条款 no_restriction，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP school_stated: MSA FAQ (https://www.analytics.gatech.edu/prospective-students/common-questions) says MSA is an official STEM degree with CIP 52.1399. Atlanta on-campus cohort starts in fall (spring only for some GT BS/MS students). Three tracks: Analytical Tools / Business Analytics / Computational Data Analytics. The online OMSA is a separate delivery with different tuition - do not use its pages.
决定：select
用时（分钟）：

## 组 analytics

名额 25，已选 5；本清单提议 8 个项目（点名 8，按排序 0）。

我要加的学校：

### 点名

#### 项目 mit-other-businessanalytics — Massachusetts Institute of Technology — Master of Business Analytics (MBAn)
- IPEDS：CIP 52.1399（Management Sciences and Quantitative Methods, Other.），硕士授予 78，国际学生 58，STEM：是，工作表排名 78
- 显示方向：analytics（按实际 CIP 登记，06 §2.8；CIP 来源：学校声明）
- 学位 / 授课 / 入学季：other MBAn / on_campus / fall；院系：MIT Sloan School of Management
- 页面：
  - pg-0326 program_home（program）https://mitsloan.mit.edu/master-of-business-analytics — robots no，条款 no_restriction，网址检查 robots_unavailable
  - pg-0327 admissions（program）https://mitsloan.mit.edu/master-of-business-analytics/admissions — robots no，条款 no_restriction，网址检查 robots_unavailable
  - pg-0328 requirements（program）https://mitsloan.mit.edu/master-of-business-analytics/admissions/how-to-apply — robots no，条款 no_restriction，网址检查 robots_unavailable
  - pg-0329 tuition（program）https://mitsloan.mit.edu/master-of-business-analytics/admissions/tuition-and-financial-aid — robots no，条款 no_restriction，网址检查 robots_unavailable
  - pg-0330 faq（program）https://mitsloan.mit.edu/master-of-business-analytics/admissions/frequently-asked-questions — robots no，条款 no_restriction，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP 52.1399 stated by MIT ISO list "MIT Academic Programs - STEM OPT Eligible (as of June 26 2026)" https://iso.mit.edu/wp-content/uploads/2026/07/2026_0626_MIT_CIP_Code_STEM-OPT-Eligible.pdf (Course 15 option N: Management - Business Analytics; on DHS STEM list). 12-month full-time only on campus in Cambridge (FAQ); fall start only; no online version.
决定：select
用时（分钟）：

#### 项目 ucla-ms-businessanalytics — University of California-Los Angeles — Master of Science in Business Analytics
- IPEDS：CIP 52.1301（Management Science.），硕士授予 737，国际学生 181，STEM：是，工作表排名 23
- 显示方向：analytics（按实际 CIP 登记，06 §2.8；CIP 来源：推测）
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：UCLA Anderson School of Management
- 页面：
  - pg-0331 program_home（program）https://www.anderson.ucla.edu/degrees/master-of-science-in-business-analytics — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0332 admissions（program）https://www.anderson.ucla.edu/degrees/master-of-science-in-business-analytics/admissions — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0333 requirements（program）https://www.anderson.ucla.edu/degrees/master-of-science-in-business-analytics/admissions/prerequisites — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0334 tuition（program）https://www.anderson.ucla.edu/degrees/master-of-science-in-business-analytics/admit-central/program-calendar-and-fees — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0335 faq（program）https://www.anderson.ucla.edu/degrees/master-of-science-in-business-analytics/admissions/faq — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no official CIP found (Dashew Center says it does not publish major CIPs; program described as STEM-certified). Chose 52.1301 Management Science (largest UCLA mgmt_sci row; Anderson MBAs were recoded to Management Science); 52.1399 is the alternative. 15-month full-time; fall start (on-campus instruction begins September per program calendar).
决定：select
用时（分钟）：

#### 项目 usc-ms-businessanalytics — University of Southern California — Master of Science in Business Analytics
- IPEDS：CIP 30.7102（Business Analytics.），硕士授予 208，国际学生 147，STEM：是，工作表排名 11
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：USC Marshall School of Business
- 页面：
  - pg-0336 program_home（program）https://www.marshall.usc.edu/programs/graduate-programs/specialized-masters/ms-business-analytics — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0337 admissions（program）https://www.marshall.usc.edu/programs/graduate-programs/specialized-masters/ms-business-analytics/admissions — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0338 tuition（program）https://www.marshall.usc.edu/programs/graduate-programs/specialized-masters/ms-business-analytics/tuition-and-fees — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0100（已登记，沿用） grad_school_intl（graduate_school）https://gradadm.usc.edu/prospective-international-students/english-proficiency/ — robots no，条款 no_restriction，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred 30.7102 Business Analytics: no USC/OIS page states the code; it is USC's only business-analytics CIP row (147 intl completions) and is on the DHS STEM list; program is STEM-designated. Full-time on campus; Fall admission only; 33 units in 3- or 4-semester options.
决定：select
用时（分钟）：

#### 项目 utaustin-ms-businessanalyticsandai — The University of Texas at Austin — Master of Science in Business Analytics and Artificial Intelligence
- IPEDS：CIP 30.7102（Business Analytics.），硕士授予 184，国际学生 99，STEM：是，工作表排名 14
- 学位 / 授课 / 入学季：ms / on_campus / summer；院系：McCombs School of Business
- 页面：
  - pg-0339 program_home（program）https://www.mccombs.utexas.edu/graduate/specialized-masters/ms-business-analytics-and-artificial-intelligence/on-campus/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0340 requirements（program）https://www.mccombs.utexas.edu/graduate/specialized-masters/ms-business-analytics-and-artificial-intelligence/on-campus/admissions/application-process/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0341 tuition（program）https://www.mccombs.utexas.edu/graduate/specialized-masters/ms-business-analytics-and-artificial-intelligence/on-campus/admissions/tuition-financial-aid/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0342 faq（program）https://www.mccombs.utexas.edu/graduate/specialized-masters/ms-business-analytics-and-artificial-intelligence/on-campus/admissions/faq/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0343 grad_school_intl（graduate_school）https://graduate.utexas.edu/admissions/apply/international — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：RENAMED: formerly MS in Business Analytics (MSBA); now MS Business Analytics and AI (MSBAi) effective Aug 2026. CIP inferred 30.7102 Business Analytics (UT's only business-analytics CIP row; no official CIP source found; program STEM-designated). 10-month full-time on campus in Austin; first term is summer (loan periods start in June). Separate online/working-professional version exists - not registered.
决定：select
用时（分钟）：

#### 项目 columbia-ms-businessanalytics — Columbia University in the City of New York — Master of Science in Business Analytics
- IPEDS：CIP 30.7102（Business Analytics.），硕士授予 184，国际学生 159，STEM：是，工作表排名 10
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Industrial Engineering and Operations Research (Columbia Engineering) with Columbia Business School
- 页面：
  - pg-0344 program_home（department）https://ieor.columbia.edu/business-analytics-msba — robots yes，条款 prohibits_automated_access，网址检查 error 403
  - pg-0051（已登记，沿用） admissions（graduate_school）https://www.engineering.columbia.edu/admissions-aid/graduate-admissions/apply-now — robots yes，条款 prohibits_automated_access，网址检查 error 403
  - pg-0077（已登记，沿用） requirements（graduate_school）https://www.engineering.columbia.edu/admissions-aid/graduate-admissions/how-apply/application-requirements — robots yes，条款 prohibits_automated_access，网址检查 error 403
  - pg-0078（已登记，沿用） tuition（graduate_school）https://bulletin.columbia.edu/columbia-engineering/graduate-studies/graduate-tuition-fees-payments/ — robots no，条款 unclear，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：blocked: 403 on WebFetch (also engineering.columbia.edu program page and ieor timelines page 403; bulletin page 503); URL confirmed official by search results. CIP inferred 30.7102 Business Analytics (Columbia provost CIP page 403; no ISSO list found); program STEM-designated. Full-time 3-semester 36 credits; fall start per search snippets of the IEOR timeline page - unverified directly.
决定：select
用时（分钟）：

#### 项目 cmu-ms-businessanalytics — Carnegie Mellon University — Master of Science in Business Analytics
- IPEDS：CIP 52.1301（Management Science.），硕士授予 304，国际学生 124，STEM：是，工作表排名 35
- 显示方向：analytics（按实际 CIP 登记，06 §2.8；CIP 来源：推测）
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Tepper School of Business
- 页面：
  - pg-0345 program_home（program）https://www.cmu.edu/tepper/programs/master-business-analytics/full-time — robots yes，条款 unclear，网址检查 ok 200
  - pg-0346 requirements（program）https://www.cmu.edu/tepper/programs/master-business-analytics/admissions/apply — robots yes，条款 unclear，网址检查 ok 200
  - pg-0347 tuition（university）https://www.cmu.edu/sfs/tuition/graduate/tepper/full-msba.html — robots yes，条款 unclear，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：Full-time on-campus (Pittsburgh) 9-month version; a separate part-time online MSBA exists - not registered. CIP inferred, low confidence: no OIE/registrar CIP source found. Chose 52.1301 Management Science (CMU row with 124 intl completions, consistent with Tepper STEM business degrees); alternative is 30.7199 Data Analytics Other. Fall start inferred from SFS page (units split fall/spring).
决定：select
用时（分钟）：

#### 项目 emory-ms-businessanalytics — Emory University — Master of Science in Business Analytics
- IPEDS：CIP 52.1399（Management Sciences and Quantitative Methods, Other.），硕士授予 128，国际学生 102，STEM：是，工作表排名 45
- 显示方向：analytics（按实际 CIP 登记，06 §2.8；CIP 来源：学校声明）
- 学位 / 授课 / 入学季：ms / on_campus / summer；院系：Goizueta Business School
- 页面：
  - pg-0348 program_home（program）https://goizueta.emory.edu/msba — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0349 admissions（program）https://goizueta.emory.edu/msba/admissions — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0350 requirements（program）https://goizueta.emory.edu/msba/admissions/application — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0351 tuition（program）https://goizueta.emory.edu/msba/admissions/tuition — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0352 faq（program）https://goizueta.emory.edu/msba/faq — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP 52.1399 stated in Emory Provost list "Emory University Degree/Award Programs by Level" (Aug 2026) https://provost.emory.edu/planning-administration/_includes/documents/sections/accreditation/Emory-Academic-Program-Cipcodes.pdf (Business Analytics MSBA). Full-time; classes start in July; 10- or 16-month options. Separate xMSBA (working professionals) not registered.
决定：select
用时（分钟）：

#### 项目 uci-ms-businessanalytics — University of California-Irvine — Master of Science in Business Analytics
- IPEDS：CIP 52.1301（Management Science.），硕士授予 188，国际学生 122，STEM：是，工作表排名 37
- 显示方向：analytics（按实际 CIP 登记，06 §2.8；CIP 来源：推测）
- 学位 / 授课 / 入学季：ms / on_campus / summer；院系：Paul Merage School of Business
- 页面：
  - pg-0353 program_home（program）https://merage.uci.edu/programs/masters/master-science-business-analytics/index.html — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0354 admissions（program）https://merage.uci.edu/programs/masters/master-science-business-analytics/admissions.html — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0355 tuition（university）https://www.reg.uci.edu/fees/2026-2027/businessanalytics.pdf — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0356 faq（program）https://merage.uci.edu/programs/masters/master-science-business-analytics/faqs.html — robots yes，条款 no_restriction，网址检查 ok 200
- 建议：自动抓取（按目前检查结果）
- 提示：CIP inferred: no UCI International Center or registrar CIP source found; program STEM-designated. Chose 52.1301 Management Science (largest UCI mgmt_sci row, 122 intl completions); alternative 52.1399. 1-year full-time on campus; starts late July (summer). Separate part-time online MSBA exists - not registered.
决定：select
用时（分钟）：

## 组 stats

名额 20，已选 4；本清单提议 7 个项目（点名 7，按排序 0）。

我要加的学校：UCLA MAS in Statistics and Data Science：按 27.0599 登记，CIP 来源记为推测

### 点名

#### 项目 stanford-ms-statistics — Stanford University — Master of Science in Statistics
- IPEDS：CIP 27.0501（Statistics, General.），硕士授予 60，国际学生 34，STEM：是，工作表排名 15
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Statistics
- 页面：
  - pg-0357 program_home（department）https://statistics.stanford.edu/graduate-programs/statistics-ms — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0358 admissions（department）https://statistics.stanford.edu/admissions/ms-admissions — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0359 requirements（department）https://statistics.stanford.edu/msadmissions/external-appl/applying-ms — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0360 deadlines（department）https://statistics.stanford.edu/admissions/graduate-admissions — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0361 tuition（university）https://studentservices.stanford.edu/tuition-rates/2026-2027-graduate-and-professional-tuition-rates — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0362 grad_school_intl（graduate_school）https://gradadmissions.stanford.edu/apply/test-scores — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no Stanford-published STEM/CIP list found (Bechtel STEM OPT page only points to the DHS list); 27.0501 is the only stats-group candidate row. On campus (page says it is not an online degree; part-time professional option still requires campus attendance). Autumn-quarter admission only (applying-ms page). One MS degree with a general track and a Data Science track (Statistics DS); same application. Internal coterm path exists for Stanford students. Department requirements page statistics.stanford.edu/msadmissionsms/external-candidates is behind SUNet login - not registered.
决定：select
用时（分钟）：

#### 项目 uchicago-ms-statistics — University of Chicago — Master of Science in Statistics
- IPEDS：CIP 27.0501（Statistics, General.），硕士授予 44，国际学生 36，STEM：是，工作表排名 14
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Statistics (Physical Sciences Division)
- 页面：
  - pg-0363 program_home（department）https://stat.uchicago.edu/academics/ms-in-statistics/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0364 requirements（department）https://stat.uchicago.edu/academics/ms-in-statistics/admission-requirements/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0365 admissions（university）https://advancedscholars.uchicago.edu/how-to-apply/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0366 tuition（university）https://bursar.uchicago.edu/tuition-and-fees/tuition-and-fees-2026-27/tuition-and-fees-2026-27-physical-sciences-division — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: UChicago OIA STEM OPT page only points to the DHS list and the I-20; no program CIP list found; 27.0501 is the stats candidate row. Delivery and start term not stated explicitly; in-person program (seminars/consulting) completed in 1-2 academic years; application rounds are for next-autumn enrollment so intake recorded as fall. Old URL stat.uchicago.edu/admissions/about-ms/ redirects here. Department FAQ URL returns 404.
决定：select
用时（分钟）：

#### 项目 yale-ma-statistics — Yale University — Master of Arts in Statistics
- IPEDS：CIP 27.0501（Statistics, General.），硕士授予 25，国际学生 13，STEM：是，工作表排名 35
- 学位 / 授课 / 入学季：ma / on_campus / fall；院系：Department of Statistics and Data Science
- 页面：
  - pg-0367 program_home（department）https://statistics.yale.edu/graduates/terminal-mams-programs — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0368 admissions（department）https://statistics.yale.edu/graduates/terminal-mams-programs/terminal-mams-admissions — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0369 requirements（graduate_school）https://gsas.yale.edu/programs-of-study/statistics — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0370 tuition（graduate_school）https://gsas.yale.edu/resources/graduate-financial-aid/tuition-and-fees — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no Yale OISS program CIP list found (OISS only refers to the I-20 and DHS list); 27.0501 is the only stats-group candidate row. Terminal MA (8 courses) and MS in Statistics & Data Science (12 courses / 3 semesters) share one department admissions process; applicants pick one and can switch via departmental transfer. Fall entry (GSAS single December deadline cycle). Full-time on campus; mostly self-funded. Sibling program yale-ms-statisticsanddatascience proposed separately with shared department pages.
决定：select
用时（分钟）：

#### 项目 yale-ms-statisticsanddatascience — Yale University — Master of Science in Statistics and Data Science
- IPEDS：CIP 27.0501（Statistics, General.），硕士授予 25，国际学生 13，STEM：是，工作表排名 35
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Statistics and Data Science
- 页面：
  - pg-0367 program_home（department）https://statistics.yale.edu/graduates/terminal-mams-programs — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0368 admissions（department）https://statistics.yale.edu/graduates/terminal-mams-programs/terminal-mams-admissions — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0371 requirements（graduate_school）https://gsas.yale.edu/programs-of-study/statistics-data-science — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0370 tuition（graduate_school）https://gsas.yale.edu/resources/graduate-financial-aid/tuition-and-fees — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no Yale OISS program CIP list found (OISS only refers to the I-20 and DHS list); 27.0501 is the only stats-group candidate row. Terminal MA (8 courses) and MS in Statistics & Data Science (12 courses / 3 semesters) share one department admissions process; applicants pick one and can switch via departmental transfer. Fall entry (GSAS single December deadline cycle). Full-time on campus; mostly self-funded. Sibling program yale-ma-statistics shares department pages.
决定：select
用时（分钟）：

#### 项目 ucberkeley-ma-statisticsanddatascience — University of California-Berkeley — Master of Arts in Statistics and Data Science (MASDS)
- IPEDS：CIP 27.0501（Statistics, General.），硕士授予 42，国际学生 25，STEM：是，工作表排名 20
- 学位 / 授课 / 入学季：ma / on_campus / fall；院系：Department of Statistics
- 页面：
  - pg-0372 program_home（department）https://statistics.berkeley.edu/academics/masters/overview — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0373 requirements（department）https://statistics.berkeley.edu/academics/masters/applying — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0374 deadlines（graduate_school）https://grad.berkeley.edu/program/statistics-and-data-science-ma/ — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0375 tuition（university）https://registrar.berkeley.edu/tuition-fees-residency/tuition-fees/fee-schedule — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0201（已登记，沿用） grad_school_intl（graduate_school）https://grad.berkeley.edu/admissions/application-process/requirements/ — robots yes，条款 no_restriction，网址检查 error 403
- 建议：人工保存（按目前检查结果）
- 提示：RENAMED: nominated as MA Statistics; now Master of Arts in Statistics and Data Science (MASDS). CIP inferred: Berkeley International Office keeps a UCB Major/CIP list as a Google Sheet that WebFetch could not read (only title shown); 27.0501 is the stats candidate row - owner may verify in that sheet. 10-month full-time in-person program; no part-time/online; fall admission only; third-semester option ends with 2026/27 cohort. A separate 5th-year MA for UCB undergraduates only is excluded.
决定：select
用时（分钟）：

#### 项目 duke-ms-statisticalscience — Duke University — Master of Science in Statistical Science (MSS)
- IPEDS：CIP 27.0501（Statistics, General.），硕士授予 52，国际学生 44，STEM：是，工作表排名 12
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Statistical Science
- 页面：
  - pg-0376 program_home（department）https://stat.duke.edu/ms — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0377 admissions（department）https://stat.duke.edu/ms/prospective-students/how-apply — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0378 requirements（graduate_school）https://gradschool.duke.edu/academics/programs-degrees/statistical-science-ms/ — robots yes，条款 unclear，网址检查 ok 200
  - pg-0258（已登记，沿用） grad_school_intl（graduate_school）https://gradschool.duke.edu/admissions/application-instructions/english-language-proficiency-test-scores/ — robots yes，条款 unclear，网址检查 ok 200
  - pg-0259（已登记，沿用） tuition（graduate_school）https://gradschool.duke.edu/financial-support/tuition-fees-and-phd-stipend-schedule/ — robots yes，条款 unclear，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: Duke Visa Services/Career Hub only point to the DHS list; no Duke program CIP list found; 27.0501 is the stats candidate row. Two-year full-time on-campus program; fall entry (Graduate School listing). Degree is an MS (Graduate School calls it M.S. in Statistical Science; department brands it MSS).
决定：select
用时（分钟）：

#### 项目 uw-ms-statisticsadvancedmethodsanddataanalysis — University of Washington-Seattle Campus — Master of Science in Statistics: Advanced Methods and Data Analysis
- IPEDS：CIP 27.0501（Statistics, General.），硕士授予 46，国际学生 34，STEM：是，工作表排名 16
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Statistics
- 页面：
  - pg-0379 program_home（department）https://stat.uw.edu/academics/graduate/fulltimemasters — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0380 admissions（graduate_school）https://apply.grad.uw.edu/portal/prog_detail_find_a_program?progid=0-C-STAT-20-25 — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0381 requirements（department）https://stat.uw.edu/academics/graduate/applying — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0382 tuition（program）https://stat.uw.edu/academics/graduate/programs/fulltimemasters/tuitionandfees — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0383 grad_school_intl（graduate_school）https://grad.uw.edu/policies/3-2-graduate-school-english-language-proficiency-requirements/ — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP school_stated: UW Graduate School program detail (apply.grad.uw.edu progid 0-C-STAT-20-25) lists the degree with CIP 27.0501. Full-time fee-based (self-sustaining) MS on the Seattle campus; autumn entry only; most finish in winter of year 2. Separate part-time/concurrent MS (stat.uw.edu/academics/graduate/masters) not proposed. blocked: TLS certificate error (unable to verify the first certificate) on WebFetch for stat.uw.edu; URL taken from search results on the official domain
决定：select
用时（分钟）：

## 组 cs

名额 15，已选 15；本清单提议 10 个项目（点名 10，按排序 0）。

我要加的学校：

### 点名

#### 项目 stanford-ms-computerscience — Stanford University — Master of Science in Computer Science
- IPEDS：CIP 11.0701（Computer Science.），硕士授予 434，国际学生 110，STEM：是，工作表排名 91
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Computer Science
- 页面：
  - pg-0384 program_home（department）https://www.cs.stanford.edu/admissions/masters-admissions — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0385 requirements（department）https://www.cs.stanford.edu/admissions/graduate-application-checklists — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0386 deadlines（department）https://www.cs.stanford.edu/admissions-graduate-application-deadlines — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0362 grad_school_intl（graduate_school）https://gradadmissions.stanford.edu/apply/test-scores — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0361 tuition（university）https://studentservices.stanford.edu/tuition-rates/2026-2027-graduate-and-professional-tuition-rates — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: 11.0701 is the only cs row for Stanford; no school CIP list found. Department admissions page doubles as program overview; full-time on campus (part-time HCP via Stanford Online is the same degree). Deadlines page says one admissions cycle starting autumn quarter. Bulletin page https://bulletin.stanford.edu/programs/CS-MS not registered.
决定：select
用时（分钟）：

#### 项目 uiuc-ms-computerscience — University of Illinois Urbana-Champaign — Master of Science in Computer Science (thesis)
- IPEDS：CIP 11.0701（Computer Science.），硕士授予 1094，国际学生 567，STEM：是，工作表排名 13
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Siebel School of Computing and Data Science
- 页面：
  - pg-0387 program_home（department）https://siebelschool.illinois.edu/academics/graduate/ms-program — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0388 requirements（department）https://siebelschool.illinois.edu/admissions/graduate/applications-process-requirements — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0389 deadlines（department）https://siebelschool.illinois.edu/admissions/graduate/application-deadlines — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0390 grad_school_intl（graduate_school）https://grad.illinois.edu/admissions/international-applicants — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0145（已登记，沿用） tuition（university）https://www.registrar.illinois.edu/g-tuition-rates-2627/ — robots yes，条款 unclear，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: 11.0701 is the only cs row for UIUC; no school-stated CIP found. Research MS with thesis; fall-only per degree options and deadlines pages. Separate from the on-campus MCS (uiuc-other-computerscience) which is a separate application option.
决定：select
用时（分钟）：

#### 项目 uiuc-other-computerscience — University of Illinois Urbana-Champaign — Master of Computer Science (MCS)
- IPEDS：CIP 11.0701（Computer Science.），硕士授予 1094，国际学生 567，STEM：是，工作表排名 13
- 学位 / 授课 / 入学季：other MCS / on_campus / fall;spring；院系：Siebel School of Computing and Data Science
- 页面：
  - pg-0391 program_home（department）https://siebelschool.illinois.edu/academics/graduate/professional-mcs/campus-master-computer-science — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0392 admissions（department）https://siebelschool.illinois.edu/academics/graduate/professional-mcs/app-info — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0388 requirements（department）https://siebelschool.illinois.edu/admissions/graduate/applications-process-requirements — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0389 deadlines（department）https://siebelschool.illinois.edu/admissions/graduate/application-deadlines — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0393 tuition（department）https://siebelschool.illinois.edu/academics/graduate/professional-mcs/tuition-fees — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0390 grad_school_intl（graduate_school）https://grad.illinois.edu/admissions/international-applicants — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: 11.0701 is the only cs row for UIUC. On-campus (Urbana) non-thesis MCS; listed as its own option with fall and spring entry on degree options and deadlines pages. Becomes a self-supporting program for students first enrolling Fall 2027 (no waiver-generating assistantships). Online MCS and MCS Chicago are separate options; not proposed.
决定：select
用时（分钟）：

#### 项目 umich-ms-computerscienceandengineering — University of Michigan-Ann Arbor — Master of Science / Master of Science in Engineering in Computer Science and Engineering (MS/MSE)
- IPEDS：CIP 11.0101（Computer and Information Sciences, General.），硕士授予 220，国际学生 80，STEM：是，工作表排名 116
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Computer Science and Engineering Division (EECS)
- 页面：
  - pg-0394 program_home（department）https://cse.engin.umich.edu/academics/graduate/graduate-programs/masters-in-cse/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0395 admissions（department）https://cse.engin.umich.edu/academics/graduate/admissions/apply/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0245（已登记，沿用） grad_school_intl（graduate_school）https://rackham.umich.edu/admissions/applying/tests/ — robots yes，条款 unclear，网址检查 error 403
  - pg-0170（已登记，沿用） tuition（university）https://ro.umich.edu/tuition-residency/tuition-fees/2026-2027/graduate/full-term/college-engineering-graduate-full-term — robots yes，条款 no_restriction，网址检查 error 403
- 建议：人工保存（按目前检查结果）
- 提示：blocked: 403 on WebFetch for all cse.engin.umich.edu and rackham program pages; URLs taken from official search results. CIP inferred: 11.0101 is the only cs row for UMich. MS and MSE share identical requirements (engineering bachelor's may choose MSE) so proposed as one program. Fall only (no winter/spring-summer admission per search snippet); daytime only; applications via Rackham.
决定：select
用时（分钟）：

#### 项目 ucla-ms-computerscience — University of California-Los Angeles — Master of Science in Computer Science
- IPEDS：CIP 11.0701（Computer Science.），硕士授予 119，国际学生 59，STEM：是，工作表排名 140
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Computer Science (Samueli School of Engineering)
- 页面：
  - pg-0396 program_home（department）https://www.cs.ucla.edu/graduate-admissions/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0397 requirements（graduate_school）https://grad.ucla.edu/requirements/?app=admission&major=0201 — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0398 faq（department）https://www.cs.ucla.edu/graduate-admission-frequently-asked-questions/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0399 tuition（university）https://financialaid.ucla.edu/Graduate/Cost-of-Attendance — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：blocked: WebFetch certificate rejected on www.cs.ucla.edu; URL from official search results. Department graduate admissions page used as program home (no separate MS overview page found). CIP inferred: 11.0701 is the only cs row for UCLA. Fall only per Graduate Division page. MEng is a separate program; not proposed.
决定：select
用时（分钟）：

#### 项目 utaustin-ms-computerscience — The University of Texas at Austin — Master of Science in Computer Science
- IPEDS：CIP 11.0101（Computer and Information Sciences, General.），硕士授予 267，国际学生 102，STEM：是，工作表排名 98
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Computer Science
- 页面：
  - pg-0400 program_home（department）https://www.cs.utexas.edu/graduate/research-degrees — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0401 admissions（department）https://www.cs.utexas.edu/graduate/apply — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0402 grad_school_intl（graduate_school）https://graduate.utexas.edu/admissions/how-to-apply/international-students — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0403 tuition（university）https://onestop.utexas.edu/managing-costs/cost-tuition-rates/tuition-rates/ — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: 11.0101 is the only cs row for UT Austin. On-campus MSCS (thesis or coursework option) listed under research degrees; online MSCSO (cdso.utexas.edu) is a separate professional degree and not proposed. Fall only per department admissions FAQ (search snippet). https://www.cs.utexas.edu/graduate/prospective-students/apply redirects to a login page; not used.
决定：select
用时（分钟）：

#### 项目 jhu-other-computerscience — Johns Hopkins University — Master of Science in Engineering in Computer Science (MSE)
- IPEDS：CIP 11.0101（Computer and Information Sciences, General.），硕士授予 347，国际学生 119，STEM：是，工作表排名 79
- 学位 / 授课 / 入学季：other MSE / on_campus / fall;spring；院系：Department of Computer Science (Whiting School of Engineering)
- 页面：
  - pg-0404 program_home（department）https://www.cs.jhu.edu/academic-programs/graduate-studies/masters-computer-science/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0405 admissions（department）https://www.cs.jhu.edu/academic-programs/graduate-studies/masters-computer-science/admissions/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0406 faq（department）https://www.cs.jhu.edu/academic-programs/graduate-studies/masters-computer-science/mse-faqs/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0407 grad_school_intl（graduate_school）https://engineering.jhu.edu/admissions/graduate-admissions/full-time-programs/how-to-apply/international-students/english-proficiency-policy-test-waiver-eligibility/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0408 tuition（graduate_school）https://engineering.jhu.edu/education/graduate-studies/affording-masters-phd/cost-of-attendance/ — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: 11.0101 is the general cs row (11.0102 AI does not fit); no JHU-stated CIP found. Full-time residential; up to two online EP courses may count. EP part-time online MS in CS (ep.jhu.edu) is a separate program; not proposed. Fall and spring entry per admissions page.
决定：select
用时（分钟）：

#### 项目 brown-other-computerscience — Brown University — Master of Science in Computer Science (ScM)
- IPEDS：CIP 11.0701（Computer Science.），硕士授予 145，国际学生 80，STEM：是，工作表排名 117
- 学位 / 授课 / 入学季：other ScM / hybrid / fall;spring；院系：Department of Computer Science
- 页面：
  - pg-0409 program_home（department）https://cs.brown.edu/degrees/masters/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0410 admissions（department）https://cs.brown.edu/degrees/masters/applications/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0411 requirements（graduate_school）https://graduateprograms.brown.edu/graduate-program/computer-science-scm — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0412 faq（department）https://cs.brown.edu/degrees/masters/faq/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0313 grad_school_intl（graduate_school）https://graduateschool.brown.edu/apply/international-applicants/language-proficiency-toefl-or-ielts — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0314 tuition（university）https://sfs.brown.edu/tuition-and-fees/graduate — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP school_stated: Brown OIR list https://oir.brown.edu/policies/browns-cip-codes gives Computer Science ScM 11.0701, STEM yes. Comprehensive and AI/ML tracks; AI/ML track also offered online, so hybrid. Fall or spring entry. Application portal is apply.professional.brown.edu.
决定：select
用时（分钟）：

#### 项目 rice-other-computerscience — Rice University — Master of Computer Science (MCS)
- IPEDS：CIP 11.0101（Computer and Information Sciences, General.），硕士授予 158，国际学生 126，STEM：是，工作表排名 76
- 学位 / 授课 / 入学季：other MCS / on_campus / fall;spring；院系：Department of Computer Science
- 页面：
  - pg-0413 program_home（department）https://csweb.rice.edu/academics/graduate-programs/master-computer-science — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0316 requirements（department）https://csweb.rice.edu/academics/graduate-programs/admission/graduate-program-application — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0317 grad_school_intl（graduate_school）https://graduate.rice.edu/admissions/language-proficiency-requirements — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0318 tuition（university）https://ga.rice.edu/graduate-students/student-services-organizations/tuition-fees-expenses/ — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: 11.0101 is the only cs row for Rice; no school CIP list found. On-campus (Houston) non-thesis MCS; fall and spring intake. Online MCS is a separate program; not proposed. cs.rice.edu redirects here; a near-duplicate page https://csweb.rice.edu/academics/graduate-programs/master-computer-science also describes the on-campus MCS.
决定：select
用时（分钟）：

#### 项目 umd-ms-computerscience — University of Maryland-College Park — Master of Science in Computer Science
- IPEDS：CIP 11.0701（Computer Science.），硕士授予 78，国际学生 37，STEM：是，工作表排名 170
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Computer Science
- 页面：
  - pg-0414 program_home（department）https://www.cs.umd.edu/grad/ms-catalog — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0415 admissions（department）https://www.cs.umd.edu/grad/apply — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0416 grad_school_intl（graduate_school）https://gradschool.umd.edu/admissions/english-language-proficiency-requirements — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0417 tuition（university）https://billpay.umd.edu/GraduateTuition — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: 11.0701 is the only cs row for UMD; Graduate School STEM page lists Computer Science (CMSC) as STEM but gives no CIP. Research-oriented MS (scholarly paper default or thesis). Fall only for external applicants.
决定：select
用时（分钟）：

## 组 ece

名额 10，已选 10；本清单提议 6 个项目（点名 6，按排序 0）。

我要加的学校：

### 点名

#### 项目 stanford-ms-electricalengineering — Stanford University — Master of Science in Electrical Engineering
- IPEDS：CIP 14.1001（Electrical and Electronics Engineering.），硕士授予 134，国际学生 49，STEM：是，工作表排名 45
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Electrical Engineering (School of Engineering)
- 页面：
  - pg-0418 program_home（program）https://ee.stanford.edu/admissions/ms — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0419 admissions（department）https://ee.stanford.edu/admissions/eligibility — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0420 requirements（department）https://ee.stanford.edu/admissions/required-materials — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0362 grad_school_intl（graduate_school）https://gradadmissions.stanford.edu/apply/test-scores — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0361 tuition（university）https://studentservices.stanford.edu/tuition-rates/2026-2027-graduate-and-professional-tuition-rates — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP 14.1001 inferred (no Stanford-stated CIP found; Bechtel STEM page only links the DHS list; only ece candidate row). Terminal coursework MS, autumn quarter start only (stated on page). An online part-time route via Stanford Center for Professional Development exists but is a separate track; not registered. Program-level deadlines live on this page.
决定：select
用时（分钟）：

#### 项目 ucberkeley-meng-eecs — University of California-Berkeley — Master of Engineering in Electrical Engineering and Computer Sciences
- IPEDS：CIP 14.1001（Electrical and Electronics Engineering.），硕士授予 171，国际学生 84，STEM：是，工作表排名 25
- 学位 / 授课 / 入学季：meng / on_campus / fall；院系：Department of Electrical Engineering and Computer Sciences (College of Engineering; Fung Institute)
- 页面：
  - pg-0421 program_home（program）https://eecs.berkeley.edu/academics/graduate/industry-programs/meng/ — robots yes，条款 not_checked，网址检查 error 403
  - pg-0422 admissions（program）https://eecs.berkeley.edu/academics/graduate/industry-programs/meng/apply/ — robots yes，条款 not_checked，网址检查 error 403
  - pg-0423 faq（program）https://eecs.berkeley.edu/academics/graduate/industry-programs/meng/faq/ — robots yes，条款 not_checked，网址检查 error 403
  - pg-0201（已登记，沿用） grad_school_intl（graduate_school）https://grad.berkeley.edu/admissions/application-process/requirements/ — robots yes，条款 no_restriction，网址检查 error 403
  - pg-0202（已登记，沿用） tuition（graduate_school）https://funginstitute.berkeley.edu/programs-centers/full-time-program/learn-more/tuition-financial-aid/ — robots yes，条款 no_restriction，网址检查 error 403
- 建议：人工保存（按目前检查结果）
- 提示：CIP 14.1001 inferred: Berkeley International Office major/CIP list is a Google Sheet that could only be partly read (first rows only; CSV export returned 401, not pursued). Program covers both EE and CS concentrations, so the school might code it differently (e.g. CS); owner may want to confirm. One-year full-time program, Fall start only; Fung Institute runs the shared MEng program experience. A separate research MS/PhD and a 5th-year MS (Berkeley students only) exist.
决定：select
用时（分钟）：

#### 项目 uiuc-meng-electricalcomputerengineering — University of Illinois Urbana-Champaign — Master of Engineering in Electrical and Computer Engineering
- IPEDS：CIP 14.1001（Electrical and Electronics Engineering.），硕士授予 129，国际学生 91，STEM：是，工作表排名 22
- 学位 / 授课 / 入学季：meng / on_campus / fall;spring；院系：Department of Electrical and Computer Engineering (Grainger College of Engineering)
- 页面：
  - pg-0424 program_home（program）https://ece.illinois.edu/academics/grad/meng-campus — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0425 admissions（program）https://ece.illinois.edu/admissions/graduate/meng-degree — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0426 deadlines（department）https://ece.illinois.edu/admissions/graduate/graduate-dates-and-deadlines — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0145（已登记，沿用） tuition（university）https://www.registrar.illinois.edu/g-tuition-rates-2627/ — robots yes，条款 unclear，网址检查 ok 200
  - pg-0390 grad_school_intl（graduate_school）https://grad.illinois.edu/admissions/international-applicants — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP 14.1001 inferred (no UIUC-stated CIP found; catalog page returned 403 on WebFetch; Senate proposal PDF could not be text-extracted). Same program code covers on-campus and online; on-campus admits Fall and Spring (stated on admissions page). Self-funded professional degree.
决定：select
用时（分钟）：

#### 项目 cornell-meng-electricalcomputerengineering — Cornell University — Master of Engineering in Electrical and Computer Engineering
- IPEDS：CIP 14.1001（Electrical and Electronics Engineering.），硕士授予 153，国际学生 91，STEM：是，工作表排名 21
- 学位 / 授课 / 入学季：meng / on_campus / fall;spring；院系：School of Electrical and Computer Engineering (Cornell Engineering)
- 页面：
  - pg-0427 program_home（program）https://www.duffield.cornell.edu/ece/meng-electrical-computer-engineering-ithaca/ — robots no，条款 no_restriction，网址检查 robots_unavailable
  - pg-0428 requirements（program）https://www.duffield.cornell.edu/ece/meng-electrical-computer-engineering-ithaca/admission-requirements-ithaca-campus/ — robots no，条款 no_restriction，网址检查 robots_unavailable
  - pg-0081（已登记，沿用） tuition（university）https://bursar.cornell.edu/students-parents/tuition-rates-and-fees — robots no，条款 no_restriction，网址检查 robots_unavailable
  - pg-0207（已登记，沿用） grad_school_intl（graduate_school）https://gradschool.cornell.edu/admissions/application-steps/required-tests/english-language-proficiency-requirement-2/ — robots no，条款 no_restriction，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP 14.1001 inferred (no Cornell-stated CIP found; Graduate School field page now redirects to catalog.cornell.edu which returned 403 on WebFetch). Ithaca campus; Fall and Spring admittance with rolling review (stated on requirements page). Cornell Tech in NYC appears to run its own ECE-related MEng; not researched or registered.
决定：select
用时（分钟）：

#### 项目 ucla-ms-electricalcomputerengineering — University of California-Los Angeles — Master of Science in Electrical and Computer Engineering
- IPEDS：CIP 14.1001（Electrical and Electronics Engineering.），硕士授予 216，国际学生 129，STEM：是，工作表排名 13
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Electrical and Computer Engineering (Samueli School of Engineering)
- 页面：
  - pg-0429 program_home（program）https://www.ee.ucla.edu/m-s/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0430 admissions（department）https://www.ee.ucla.edu/graduate-application-requirements/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0431 requirements（graduate_school）https://grad.ucla.edu/requirements/?app=admission&major=0333 — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0432 grad_school_intl（graduate_school）https://grad.ucla.edu/admissions/english-requirements/ — robots yes，条款 no_restriction，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：blocked: certificate rejected on WebFetch for all www.ee.ucla.edu pages; URL taken from search results and from the Graduate Division program page (which links ee.ucla.edu as program website). CIP 14.1001 inferred (no UCLA-stated CIP found; a WSCUC listing, not a school source, shows 14.1001). Fall only (Graduate Division requirements page). Online MSOL Electrical track is a separate program; not registered.
决定：select
用时（分钟）：

#### 项目 purdue-ms-electricalcomputerengineering — Purdue University-Main Campus — Master of Science in Electrical and Computer Engineering (MSECE)
- IPEDS：CIP 14.1001（Electrical and Electronics Engineering.），硕士授予 286，国际学生 128，STEM：是，工作表排名 14
- 学位 / 授课 / 入学季：ms / on_campus / fall;spring；院系：Elmore Family School of Electrical and Computer Engineering (College of Engineering)
- 页面：
  - pg-0433 program_home（department）https://engineering.purdue.edu/ECE/Academics/Graduates — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0434 admissions（department）https://engineering.purdue.edu/ECE/Academics/Graduates/Admissions — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0435 requirements（graduate_school）https://www.purdue.edu/academics/ogsps/admissions/gradrequirements/westlafayette/electrical-and-computer-engineering/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0436 grad_school_intl（graduate_school）https://www.purdue.edu/academics/ogsps/admissions/how-to-apply/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0437 tuition（university）https://www.purdue.edu/treasurer/finance/bursar-office/tuition/fee-rates-2026-2027/professional-masters-program-fees-2026-2027/ — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP 14.1001 inferred (no Purdue-stated CIP found; ISS STEM page points to I-20). Residential MSECE at West Lafayette (also offered in Indianapolis); most master admits enter the Professional Master Program (PMP/Technology Innovation) but all earn the MSECE; thesis and course-only options exist. Online MSECE is separate; not registered. Fall and Spring entry (admissions guide and OGSPS page).
决定：select
用时（分钟）：

## 组 fin_eng

名额 10，已选 10；本清单提议 6 个项目（点名 6，按排序 0）。

我要加的学校：

### 点名

#### 项目 princeton-other-finance — Princeton University — Master in Finance (MFin)
- IPEDS：CIP 27.0305（Financial Mathematics.），硕士授予 25，国际学生 24，STEM：是，工作表排名 39
- 学位 / 授课 / 入学季：other MFin / on_campus / fall；院系：Bendheim Center for Finance
- 页面：
  - pg-0438 program_home（program）https://bcf.princeton.edu/academic-programs/master-in-finance/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0439 admissions（program）https://bcf.princeton.edu/academic-programs/master-in-finance/apply-for-the-master-in-finance-program/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0440 faq（program）https://bcf.princeton.edu/academic-programs/master-in-finance/common-questions/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0441 tuition（graduate_school）https://gradschool.princeton.edu/costs-funding/tuition-and-costs — robots yes，条款 not_checked，网址检查 error 403
  - pg-0442 grad_school_intl（graduate_school）https://gradschool.princeton.edu/admission-onboarding/prepare/english-proficiency — robots yes，条款 not_checked，网址检查 error 403
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no school source states a CIP; 27.0305 is the only fin_eng candidate row for Princeton. FAQ says MFin is STEM-classified. Two-year full-time daytime residential program; fall entry only, no deferrals. Tracks: Quantitative Asset Management / Data Science & FinTech / Valuation & Macro; compressed option decided after admission.
决定：select
用时（分钟）：

#### 项目 baruch-ms-financialengineering — CUNY Bernard M Baruch College — Master of Science in Financial Engineering
- IPEDS：CIP 27.0305（Financial Mathematics.），硕士授予 23，国际学生 21，STEM：是，工作表排名 40
- 学位 / 授课 / 入学季：ms / on_campus / fall；院系：Department of Mathematics (Weissman School of Arts and Sciences)
- 页面：
  - pg-0443 program_home（program）https://mfe.baruch.cuny.edu/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0444 admissions（program）https://mfe.baruch.cuny.edu/application-process/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0445 faq（program）https://mfe.baruch.cuny.edu/faq/ — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0446 tuition（university）https://adminfinance.baruch.cuny.edu/bursar/tuition/ — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：blocked: WebFetch TLS error (unable to verify certificate) on all mfe.baruch.cuny.edu pages; official per search results. CIP 27.0305 school_stated in Baruch graduate catalog https://baruch-graduate.catalog.cuny.edu/programs/FINENGR-MS (codes section). Fall-only admission; evening courses; full- and part-time. Extractor may also fail on this domain.
决定：select
用时（分钟）：

#### 项目 ucla-other-financialengineering — University of California-Los Angeles — Master of Financial Engineering (MFE)
- IPEDS：CIP 52.1301（Management Science.），硕士授予 737，国际学生 181，STEM：是，工作表排名 23
- 显示方向：fin_eng（按实际 CIP 登记，06 §2.8；CIP 来源：推测）
- 学位 / 授课 / 入学季：other MFE / on_campus / fall；院系：Anderson School of Management
- 页面：
  - pg-0447 program_home（program）https://www.anderson.ucla.edu/degrees/master-of-financial-engineering — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0448 admissions（program）https://www.anderson.ucla.edu/degrees/master-of-financial-engineering/admissions — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0449 requirements（program）https://www.anderson.ucla.edu/degrees/master-of-financial-engineering/admissions/requirements — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0450 grad_school_intl（program）https://www.anderson.ucla.edu/degrees/master-of-financial-engineering/admissions/international-applicants — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0451 tuition（program）https://www.anderson.ucla.edu/degrees/master-of-financial-engineering/financing — robots no，条款 not_checked，网址检查 robots_unavailable
  - pg-0452 faq（program）https://www.anderson.ucla.edu/degrees/master-of-financial-engineering/admissions/faq — robots no，条款 not_checked，网址检查 robots_unavailable
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no school source states MFE CIP; UCLA candidates lack 27.0305. Program page says STEM-designated; Anderson MBAs were reclassified to Management Science and the MFE is a Management major in the Graduate Division, so 52.1301 is most plausible (52.1399 is the alternative). Full-time ~16-month residential; September start.
决定：select
用时（分钟）：

#### 项目 uchicago-other-financialmathematics — University of Chicago — Master of Science in Financial Mathematics (MSFM)
- IPEDS：CIP 27.0305（Financial Mathematics.），硕士授予 100，国际学生 82，STEM：是，工作表排名 9
- 学位 / 授课 / 入学季：other MSFM / on_campus / fall；院系：Physical Sciences Division (Financial Mathematics Program)
- 页面：
  - pg-0453 program_home（program）https://finmath.uchicago.edu/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0454 admissions（program）https://finmath.uchicago.edu/admissions/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0455 requirements（program）https://finmath.uchicago.edu/admissions/application-requirements/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0456 tuition（program）https://finmath.uchicago.edu/admissions/tuition/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0457 faq（program）https://finmath.uchicago.edu/admissions/admission-faq/ — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no school source states CIP (OIA tells students to check I-20); 27.0305 is the fin_eng candidate row. In-person program matriculates in Autumn only; full-time accelerated or part-time evening. Sibling: separate online MSFM launched Jan 2026 (online-program pages) - not registered.
决定：select
用时（分钟）：

#### 项目 columbia-ma-mathematicsoffinance — Columbia University in the City of New York — Master of Arts in Mathematics with a specialization in Mathematics of Finance
- IPEDS：CIP 27.0502（Mathematical Statistics and Probability.），硕士授予 103，国际学生 95，STEM：是，工作表排名 3
- 显示方向：fin_eng（按实际 CIP 登记，06 §2.8；CIP 来源：推测）
- 学位 / 授课 / 入学季：ma / on_campus / fall;spring；院系：Department of Mathematics (with Department of Statistics), GSAS
- 页面：
  - pg-0458 program_home（program）https://www.math.columbia.edu/mafn/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0459 admissions（program）https://www.math.columbia.edu/mafn/admissions-2/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0460 requirements（graduate_school）https://www.gsas.columbia.edu/content/mathematics-finance — robots yes，条款 unclear，网址检查 error 403
  - pg-0053（已登记，沿用） deadlines（graduate_school）https://www.gsas.columbia.edu/content/admissions-deadlines — robots yes，条款 unclear，网址检查 error 403
  - pg-0148（已登记，沿用） tuition（graduate_school）https://www.gsas.columbia.edu/content/2026-27-academic-year-cost-attendance — robots yes，条款 unclear，网址检查 error 403
  - pg-0461 grad_school_intl（graduate_school）https://www.gsas.columbia.edu/content/information-international-applicants — robots yes，条款 unclear，网址检查 error 403
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no school source states MAFN CIP; Columbia candidates lack 27.0305. Math-dept MA co-sponsored by Statistics; 27.0502 (Mathematical Statistics and Probability) chosen as most plausible (stats MA likely 27.0501). Distinct from registered columbia-ms-financialengineering (IEOR MSFE) - separate program. Fall and Spring entry; no deferrals; no CPT.
决定：select
用时（分钟）：

#### 项目 gatech-ms-quantitativeandcomputationalfinance — Georgia Institute of Technology-Main Campus — Master of Science in Quantitative and Computational Finance
- IPEDS：CIP 27.0305（Financial Mathematics.），硕士授予 55，国际学生 48，STEM：是，工作表排名 20
- 学位 / 授课 / 入学季：ms / on_campus / fall;spring；院系：Scheller College of Business / School of Industrial and Systems Engineering / School of Mathematics
- 页面：
  - pg-0462 program_home（program）https://qcf.gatech.edu/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0463 requirements（program）https://qcf.gatech.edu/prospective-students/application-requirements — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0270（已登记，沿用） admissions（graduate_school）https://grad.gatech.edu/admissions/international/ready-to-apply — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0271（已登记，沿用） grad_school_intl（graduate_school）https://grad.gatech.edu/english-proficiency — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0089（已登记，沿用） tuition（university）https://bursar.gatech.edu/tuition-fees — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0464 faq（program）https://qcf.gatech.edu/prospective-students/admissions-faq — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：CIP inferred: no school source found (OIE points to Board of Regents lookup); 27.0305 is the fin_eng candidate row. Interdisciplinary program at Tech Square Atlanta; Fall (traditional) and Spring (fast/extended) entry; part-time possible in daytime classes.
决定：select
用时（分钟）：

## 补登页面

（没有补登页面）

## 汇总

- 本清单项目 45 个，页面 191 个（含沿用的已登记页面）。条款未判断的域名按不能抓取算。
- 按排序：项目 0 个，页面 0 个，不能自动抓取 0 个（0%）；若条款都判为 no_restriction：0 个（0%）。06 §2.8 上限 30%。
- 点名：项目 45 个，页面 191 个，不能自动抓取 179 个（94%）；若条款都判为 no_restriction：97 个（51%）。按需求选入，不受比例限制。

