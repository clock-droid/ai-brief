---
title: "'AI 논문 대감사' 3주: 난수 데이터에서 저자 185명 인정까지"
date: 2027-01-03T00:00:00+09:00
category: science
format: 정리
summary:
  - "12월 10일 난수 생성기 출력과 똑같은 '실험 데이터' 논문 500편이 지목된 뒤, AI로 논문 그림·데이터를 대량 검사하는 개인·단체가 줄줄이 결과를 냈어요."
  - "노벨상 수상자 베이커 연구실 논문이 걸리고, 주요 출판사가 조사에 들어갔고, NIH 원장은 모든 부정 의혹을 연방 연구진실성국에 넘기겠다고 했어요."
  - "1월 1일 기준 사이언스 오딧이 연락한 저자 중 185명이 오류를 인정했지만, 철회되거나 우려 표명이 붙은 논문은 78편이에요. 지목이 곧 부정은 아니라는 단서는 모든 감사자가 달고 있어요."
sources:
  - name: Blacklight Science — Papers that report RNG output as data
    url: https://blacklight.science/posts/papers-report-rng-data/
    published: 2026-12-10
  - name: More is Different (Dan Elton) — Detecting unreported random number generator usage in scientific papers and datasets
    url: https://moreisdifferent.blog/p/detecting-random-number-generator
    published: 2026-12-10T23:58:25+00:00
  - name: Casey Handmer — Alzheimer's research audit
    url: https://science.caseyhandmer.com/alzheimers/
    published: 2026-12-10T00:00:00+00:00
  - name: STAT — Sleuths sicced AI on a million papers. Now, a Nobel laureate's work is in question
    url: https://www.statnews.com/2026/12/14/science-sleuths-using-ai-flag-nobel-winner-david-baker-paper/
    published: 2026-12-15T03:52:00+00:00
  - name: Nature — AI flags hundreds of papers with data seemingly created by random number generators
    url: https://www.nature.com/articles/d41586-026-04116-6
    published: 2026-12-17T17:26:48+00:00
  - name: STAT — Science critics have seized on the 'Great AI Audit' of research papers to sow public doubt
    url: https://www.statnews.com/2026/12/21/great-ai-audit-science-skeptics-exploit-findings-fuel-skepticism/
    published: 2026-12-21T09:30:00+00:00
  - name: Metascience Observatory — RNG analytics
    url: https://metascienceobservatory.org/scaling-forensic-metascience/findings/rng-analytics
    published: 2026-12-27
  - name: "Casey Handmer — Parkinson's: the same pictures, again"
    url: https://science.caseyhandmer.com/parkinsons/
    published: 2026-12-28T00:00:00+00:00
  - name: X (@NIHDirector_Jay)
    url: https://x.com/NIHDirector_Jay/status/2137653554777096649
    published: 2026-12-28T20:54:00+00:00
  - name: CASRAI — NIH director says fraud allegations will go to federal integrity office as AI screens flag papers
    url: https://casrai.org/news/nih-refer-fraud-allegations-ori-ai-screens-2026
    published: 2026-12-29
  - name: "CASRAI — Science Audit: authors confirm 116 data errors after AI checks"
    url: https://casrai.org/news/science-audit-authors-confirm-116-data-errors-ai-checks-2026
    published: 2026-12-29
  - name: Science Audit (잭 위안) — 집계 페이지
    url: https://scienceaudit.ai/
    published: 2027-01-01T18:05:00+00:00
---

주) 12월 10일부터 1월 1일까지 AI로 발표된 논문을 대량 검사한 흐름을 모았어요. 개별 논문의 부정 여부를 판단하는 글이 아니에요.

예전엔 논문 속 조작 의심을 찾는 일이 몇몇 '과학 탐정'이 그림을 한 장씩 눈으로 비교하는 수작업이었어요. 지난 3주 동안 AI와 그래픽카드 한 장으로 논문 수백만 편을 훑는 사람들이 나타나면서, 지목되는 논문 수가 수작업 시절과 비교할 수 없게 늘었어요. 그 흐름을 순서대로 정리해요.

1. **난수로 만든 '실험 데이터' (12월 10일, 블랙라이트·댄 엘턴)**

   첫 불씨는 컴퓨터 난수였어요. 프로그램의 난수 생성기는 '시드(seed)'라는 출발값이 같으면 늘 같은 숫자열을 내놓는데, 파이썬 교재에 흔히 나오는 시드 42 같은 값으로 숫자열을 만들어 논문 속 측정값과 맞춰 본 거예요. 실험으로 쟀다는 숫자가 이 숫자열과 소수점까지 같다면 실험이 아니라 코드로 만든 숫자일 수 있다는 것. 데릭 카우프먼(Derik Kauffman)이 혼자 운영하는 블랙라이트 사이언스(Blacklight Science)가 의심 논문 500편 목록을 냈고, 같은 날 메타과학 연구자 댄 엘턴(Dan Elton)은 약 800만 편을 따로 검사해 419편을 추렸어요. 엘턴은 집에 있는 RTX 5090 한 장으로 8~9일 만에 전체를 돌렸다고 했어요.

   ▶ 같은 날 — 케이시 핸드머(Casey Handmer)는 알츠하이머병 논문 약 1만 4,700편의 그림 약 8만 6,000개를 대조해, 피인용 상위 200개 연구 그룹 중 17곳에서 그림 재사용을 찾았다고 밝혔어요. AI 토큰 비용은 100달러가 안 됐어요.

2. **노벨상 수상자 논문까지 (12월 15일, STAT)**

   블랙라이트 목록에 2024년 노벨 화학상 수상자 데이비드 베이커(David Baker) 연구실의 5월 네이처 논문이 있었고, 목록 공개 뒤 X에서 2편이 더 지목됐다고 STAT이 보도했어요. 유명 연구실이 걸리면서 이 흐름이 연구자 커뮤니티 밖으로 알려졌어요. 카우프먼은 STAT에 "앞으로 몇 주 동안 수천 건이 더 나올 것"이라고 했어요.

   ▶ 일주일 뒤 — 베이커는 자기 연구실 논문 200편 넘게를 AI로 직접 점검해 "우려가 있을 수 있는" 논문 3편을 더 찾았다고 밝히고, 교신저자로서 전적으로 책임진다고 했어요(STAT, 12월 21일).

3. **출판사 조사 착수 (12월 17일, 네이처)**

   네이처 뉴스팀에 따르면 스프링거 네이처·PLOS·프런티어스·테일러 앤드 프랜시스가 지목 논문 조사에 들어갔어요. 블랙라이트와 메타사이언스 옵저버토리가 약 900만 편에서 지목한 논문은 합쳐 740편(0.01% 미만)이었고, 블랙라이트 목록의 221편이 스프링거 네이처 학술지였어요. 분석자들은 원자료 공개를 요구하는 학술지일수록 더 많이 걸렸다고 설명했어요. 데이터를 투명하게 낸 곳이 먼저 검사받는 역설이 생긴 셈이에요.

4. **과학 불신의 재료로 (12월 21일, STAT)**

   한 추적 사이트 집계로 문제가 의심되는 논문이 1만 3,000편을 넘자, 백신·mRNA 회의론자들이 이를 과학 전체를 믿지 말아야 할 근거로 끌어다 쓰기 시작했다고 STAT이 전했어요. 반면 감사자들은 목표가 과학을 더 믿을 만하게 만드는 것이라고 했고, 지목 논문 상당수는 결론과 무관한 작은 문제였어요. 존스홉킨스대 연구진은 그림 세 개에서 음수 값을 그리려고 난수를 썼을 뿐 결론엔 영향이 없다고 해명했어요.

5. **병 하나에서 여러 분야로 (12월 27~28일, 옵저버토리·핸드머)**

   메타사이언스 옵저버토리는 오픈 액세스 논문 약 950만 편에서 난수 일치 563건을 찾았다며, 연구비 출처로 NIH를 밝힌 건이 56건으로 중국 국가자연과학기금(119건) 다음이라고 했어요. 핸드머는 파킨슨병·피부암·루게릭병 논문 14만 편 남짓을 내려받아 문제를 확인한 논문 432편을 공개했어요. 기계가 찾은 그림 쌍 후보 약 1,926만 개 가운데 사람이 확인한 건 아직 약 9%예요.

   ▶ 12월 28일 — 제이 바타차리아(Jay Bhattacharya) NIH 원장이 X에 부정·오류 가능성을 보여 주는 증거가 "눈사태처럼" 들어온다며, 앞으로 모든 연구 부정 의혹을 보건복지부 연구진실성국(ORI)에 넘기겠다고 밝혔어요. 다만 CASRAI에 따르면 ORI가 2025년 접수한 의혹 446건 중 부정 판정까지 간 건 2건이었어요. 부정 판정엔 고의를 입증해야 하기 때문이에요.

6. **저자들이 답하기 시작했다 (12월 24일~1월 1일, 사이언스 오딧)**

   잭 위안(Jack Yuan)의 사이언스 오딧은 공개 목록 대신 저자에게 비공개 메일을 보내는 방식을 택했어요. AI 두 개가 독립적으로 같은 문제를 재현한 논문만 문제 칸과 재현 코드를 보내요. 오류를 인정한 저자는 12월 27일 56건, 29일 116건, 1월 1일 185건으로 늘었어요(카드: 2027-01-03-0000-science-audit-185-authors-confirm). 메일을 보낸 1,201편 중 423편에서 답이 왔으니, 답한 사람 중 약 44%가 인정한 거예요. CASRAI가 전한 사례로는 피츠버그대 델고프(Delgoffe) 연구실이 2021년 네이처 논문의 원자료 파일을 만들다 열 하나를 중복으로 넣었다고 인정하고 정정본을 올리기로 했어요.

**1월 1일 기준 현황**

사이언스 오딧 페이지 기준으로 최근 30일 동안 공개적으로 문제 제기된 논문은 1만 9,417편이에요. 2013년 이후 나온 학술 논문 6,630만 편(크로스레프 기준)의 약 3,400편 중 1편꼴이에요. 그중 실제로 철회되거나 '우려 표명'이 붙은 건 78편이에요. 감사자 누구도 지목이 곧 부정이라고 말하지 않아요. 사이언스 오딧은 "질문은 오류 판정이 아니다"라고 적었고, 핸드머와 블랙라이트도 의도는 판단하지 않는다고 했어요. 핸드머는 알츠하이머 검사에 100달러도 안 되는 토큰 비용을 썼다고 했지만, 실수인지 조작인지는 원자료를 가진 저자·기관·학술지만 가릴 수 있다고 감사자들 스스로 선을 긋고 있어요. 출판사 조사 결과와 ORI 회부 건수가 다음 확인거리예요.
