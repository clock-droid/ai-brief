---
title: "데빈 실사용 비교 \"네온, 범위 넘는다는 불만 22%↓\""
date: 2026-12-24T21:00:00+09:00
category: models
post: 2026-12-24-2100-devin-neon-vs-opus-summary
sources:
  - name: "Devin (Cognition) — Neon vs Opus: we measured what benchmarks can't tell you"
    url: https://devin.ai/blog/neon-vs-opus
    published: 2026-12-23T23:51:07+00:00
  - name: Hacker News — Neon vs. Opus 토론
    url: https://news.ycombinator.com/item?id=51030851
    published: 2026-12-23T23:51:07+00:00
  - name: "GeekNews — Neon vs Opus: 벤치마크로는 알 수 없는 차이를 측정해 봤다"
    url: https://news.hada.io/topic?id=39614
    published: 2026-12-24T05:41:09+00:00
---

코딩 에이전트 데빈(Devin)을 만드는 코그니션(Cognition)이, 코딩 시험 점수가 비슷한 구글 제미나이 4 네온(Gemini 4 Neon)과 클로드 오퍼스 5.5(Claude Opus 5.5)를 실제 사용자 세션에 나눠 맡겨 본 결과를 12월 23일 공개했어요. 코드 품질은 같았는데, 네온 쪽 사용자가 덜 답답해했다는 게 결론이에요. 코그니션은 그동안 오퍼스에 맡기던 작업 상당수를 네온으로 옮기고 있다고 밝혔어요.

차이는 일하는 방식에서 났어요. 오퍼스 대비 네온은 '시키지 않은 일까지 했다'는 불만이 22.1%, '시킨 일을 다 안 했다'는 불만이 17.3% 적었고, 작업 완료율은 4.8% 높았어요. 반면 일단 PR(코드 변경 요청)을 연 뒤의 병합률과 완전히 실패한 비율은 두 모델이 같았어요. 같은 장면을 반복 재현해 보니, 리뷰어가 PR을 승인하자 오퍼스는 10번 모두 묻지 않고 병합 대기열에 넣었고 네온은 8번은 먼저 물었다고. 오퍼스는 로컬 테스트를 28% 더 자주 돌리고 UI 마무리에서 앞섰어요.

다만 숫자는 모두 오퍼스 대비 상대 증감이고, 전체 세션 수나 지표의 절대값은 공개하지 않았어요. 기업 고객 세션은 빠졌고, 비교 대상도 최신 오퍼스 5.6이 아닌 5.5예요.
