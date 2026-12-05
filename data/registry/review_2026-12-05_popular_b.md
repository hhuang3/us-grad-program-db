# 扩展批次审核清单 2026-12-05（热门项目追加：负责人点名的 Duke MIDS、UCLA MASDS（06 §2.9））

填写方法：
- 每个新域名的“条款：”填 `no_restriction`、`prohibits_automated_access` 或 `unclear`，后面可加说明。
- 每个项目的“决定：”填 `select`、`exclude <原因> <说明>`（原因用 exclusion_reason 的取值，如 `online_only`、`certificate`、`mba`、`out_of_scope`、`duplicate`、`not_admitting`、`other`）或 `backup`。
- “用时（分钟）：”填审核这个项目实际花的时间，可空。
- 补登页面的“决定：”填 `confirm` 或 `reject`。
- “我要加的学校：”写本组要补充点名的学校，Claude 再为它们准备提议。
- 没有填写的项不会改动。填完后运行 `gradprog registry apply-review <本文件>`。

## 新域名条款

#### 域名 datascience.duke.edu
- 条款页：未找到
- Claude 初步判断：No terms-of-use link in footer (only Accessibility); no duke.edu site-wide website terms known (same as stat.duke.edu).
- robots.txt：fetched（yes）
条款：

#### 域名 master.stat.ucla.edu
- 条款页：https://www.ucla.edu/terms-of-use
- Claude 初步判断：No terms link found in page content; UCLA-wide terms reused as for other ucla.edu subdomains (no automated-access restriction found there earlier).
- robots.txt：not_found（yes）
条款：

## 组 ds

名额 25，已选 12；本清单提议 1 个项目（点名 1，按排序 0）。

我要加的学校：

### 点名

#### 项目 duke-other-interdisciplinarydatascience — Duke University — Master in Interdisciplinary Data Science (MIDS)
- IPEDS：CIP 30.3001（不在候选清单）
- 显示方向：ds（按实际 CIP 登记，06 §2.8；CIP 来源：学校声明）
- 学位 / 授课 / 入学季：other MIDS / on_campus / fall；院系：Rhodes Information Initiative (iiD) and Social Science Research Institute (SSRI); degree via The Graduate School
- 页面：
  - pg-0465 program_home（program）https://datascience.duke.edu/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0466 admissions（program）https://datascience.duke.edu/admissions/requirements/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0467 faq（program）https://datascience.duke.edu/admissions/faq/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0468 requirements（graduate_school）https://gradschool.duke.edu/academics/programs-degrees/master-interdisciplinary-data-science/ — robots yes，条款 unclear，网址检查 ok 200
  - pg-0258（已登记，沿用） grad_school_intl（graduate_school）https://gradschool.duke.edu/admissions/application-instructions/english-language-proficiency-test-scores/ — robots yes，条款 unclear，网址检查 ok 200
  - pg-0259（已登记，沿用） tuition（graduate_school）https://gradschool.duke.edu/financial-support/tuition-fees-and-phd-stipend-schedule/ — robots yes，条款 unclear，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：Owner exception (06 2.9): CIP 30.3001 stated on the MIDS FAQ (STEM-designated); not a candidate row, cip_group empty, shown as ds. Two-year on-campus program, fall entry only (Graduate School listing and FAQ). Applied through Duke Graduate School application. Program tuition page only defers to the Graduate School, so not proposed; Graduate School tuition page reused.
决定：
用时（分钟）：

## 组 stats

名额 20，已选 11；本清单提议 1 个项目（点名 1，按排序 0）。

我要加的学校：

### 点名

#### 项目 ucla-other-appliedstatisticsanddatascience — University of California-Los Angeles — Master of Applied Statistics and Data Science (MASDS)
- IPEDS：CIP 27.0599（Statistics, Other.），硕士授予 35，国际学生 18，STEM：是，工作表排名 26
- 学位 / 授课 / 入学季：other MASDS / on_campus / fall；院系：Department of Statistics and Data Science
- 页面：
  - pg-0469 program_home（program）https://master.stat.ucla.edu/ — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0470 admissions（program）https://master.stat.ucla.edu/application-process.html — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0471 requirements（graduate_school）https://grad.ucla.edu/requirements/?app=admission&major=00J3 — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0432（已登记，沿用） grad_school_intl（graduate_school）https://grad.ucla.edu/admissions/english-requirements/ — robots yes，条款 no_restriction，网址检查 ok 200
  - pg-0472 tuition（program）https://master.stat.ucla.edu/cost-of-attendance.html — robots yes，条款 not_checked，网址检查 ok 200
  - pg-0473 faq（program）https://master.stat.ucla.edu/faq.html — robots yes，条款 not_checked，网址检查 ok 200
- 建议：人工保存（按目前检查结果）
- 提示：Owner decision (06 2.9): school states CIP 27.0600 (not a valid 6-digit code); registered under UCLA IPEDS row 27.0599, inferred. Formerly Master of Applied Statistics; current official name Master of Applied Statistics and Data Science (M.A.S.D.S. on Graduate Division listing), so degree_label MASDS instead of MAS. In-person evening program for working professionals (part-time); FAQ covers F-1/J-1 enrollment conditions, owner should check F-1 eligibility. Admits fall and winter (winter cycle listed on application page); intake_terms only fall since winter is not an allowed value. Major code 00J3.
决定：
用时（分钟）：

## 补登页面

（没有补登页面）

## 汇总

- 本清单项目 2 个，页面 12 个（含沿用的已登记页面）。条款未判断的域名按不能抓取算。
- 按排序：项目 0 个，页面 0 个，不能自动抓取 0 个（0%）；若条款都判为 no_restriction：0 个（0%）。06 §2.8 上限 30%。
- 点名：项目 2 个，页面 12 个，不能自动抓取 10 个（83%）；若条款都判为 no_restriction：3 个（25%）。按需求选入，不受比例限制。

