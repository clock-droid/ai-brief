---
title: "난수로 만든 '실험 데이터' 논문 700편 넘게 지목…노벨상 베이커 논문 3편도"
date: 2026-12-16T03:00:00+09:00
category: science
sources:
  - name: STAT — Sleuths sicced AI on a million papers. Now, a Nobel laureate's work is in question
    url: https://www.statnews.com/2026/12/14/science-sleuths-using-ai-flag-nobel-winner-david-baker-paper/
    published: 2026-12-15T03:52:00+00:00
  - name: More is Different (Dan Elton) — Detecting unreported random number generator usage in scientific papers and datasets
    url: https://moreisdifferent.blog/p/detecting-random-number-generator
    published: 2026-12-10T23:58:25+00:00
---

실험값이 사실은 컴퓨터 난수 생성기에서 나왔다는 의심을 받는 논문이 700편 넘게 지목됐고, 그중 3편은 2024년 노벨 화학상 수상자 데이비드 베이커(David Baker)의 논문이라고 STAT이 12월 15일 보도했어요. 이 사이트가 12월 12일 전한 '난수 탐지' 검사가 유명 연구실까지 닿은 거예요.

**누가, 어떻게 찾았어?**

시작은 27세 창업자 데릭 카우프먼(Derik Kauffman)이 혼자 운영하는 연구 부정 검증 회사 블랙라이트 사이언스(Blacklight Science)였어요. 카우프먼은 클로드(Claude) 등 AI 도구로 7주 만에 분석을 만들어, 난수 생성기로 만든 값을 실제 실험 결과처럼 낸 동료 심사 논문 500편을 발표했어요. 원리는 이래요. 프로그램에서 흔히 쓰는 난수 생성기는 같은 '시드(seed)' 값을 넣으면 늘 같은 숫자열을 내놓는데, 논문 속 측정값이 그 숫자열과 그대로 맞으면 실험으로 잰 값이라 보기 어렵다는 것. 같은 날 메타과학 연구자 댄 엘턴(Dan Elton)도 약 800만 편을 따로 검사해 결과를 공개했어요.

**누구 논문이 걸렸어?**

블랙라이트 목록에는 네이처 커뮤니케이션즈(Nature Communications) 논문 168편과 베이커 연구실의 5월 네이처(Nature) 논문 1편이 있었고, 목록이 공개된 뒤 X에서 연구자들이 베이커 논문 2편을 더 지목했어요. 베이커는 단백질 설계 업적으로 노벨상을 받고 여러 바이오 회사를 세운 인물이에요. 카우프먼은 STAT에 "앞으로 몇 주 동안 수천 건이 더 나올 것"이라고 말했어요.

**어디까지 믿어도 돼?**

지목은 아직 의심 단계예요. 난수와 일치한다는 건 데이터가 어떻게 만들어졌는지에 대한 강한 신호지만, 시뮬레이션 값을 표시 없이 섞었는지, 조작인지는 논문마다 확인이 필요해요. 다만 STAT 기사 뒷부분(유료)과 같은 소식을 다룬 사이언스(Science) 기사(접속 차단)는 확인하지 못했고, 베이커 연구실과 학술지의 대응은 이 카드에 담지 못했어요.
