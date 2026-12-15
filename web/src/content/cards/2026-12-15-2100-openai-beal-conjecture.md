---
title: "OpenAI \"빌 추측 증명\"…페르마 정리 새 증명이라고 주장"
date: 2026-12-15T21:00:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
sources:
  - name: OpenAI 수학 저장소 — History (December 14, 2026)
    url: https://github.com/openai/math/blob/main/history.md#december-14-2026
    published: 2026-12-14T00:00:00+00:00
  - name: OpenAI — Beal's conjecture and primes of order three (원고)
    url: https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf
    published: 2026-12-14T00:00:00+00:00
  - name: OpenAI 수학 저장소 — Lean 형식화 범위 안내 (묶음 385)
    url: https://github.com/openai/math/blob/main/lean/docs/385.md
  - name: X (@danintheory)
    url: https://x.com/danintheory/status/2132744117432033454
  - name: X (@askalphaxiv)
    url: https://x.com/askalphaxiv/status/2132745674936742246
  - name: 미국수학회(AMS) — Beal Prize
    url: https://www.ams.org/profession/prizes-awards/ams-prizes/beal-prize
tweet:
  author: Dan Roberts
  handle: danintheory
  text: "We made a marginal update to our math repo. https://t.co/nVDvVykfN6"
  url: https://x.com/danintheory/status/2132744117432033454
---

OpenAI가 12월 14일 수학 저장소에 빌 추측(Beal's conjecture)을 증명했다는 원고를 올렸어요. 같은 묶음 원고 4편이 에르되시–몰린–월시 추측까지 풀었다고 주장하고, 빌 추측의 Lean 형식 증명도 함께 공개했어요. 다만 아직 외부 전문가 검토 전이라 "증명했다고 주장"하는 단계예요.

**빌 추측이 뭐야?**

x^i + y^j = z^k를 만족하는 양의 정수가 있고 지수 i, j, k가 모두 3 이상이면, x·y·z는 반드시 공통 소인수를 가진다는 추측이에요. 지수가 모두 같은 경우로 좁히면 "x^n + y^n = z^n은 n≥3에서 해가 없다"는 페르마의 마지막 정리가 되는데요. 페르마 정리는 1994년 와일스가 증명했지만, 지수가 서로 다를 때까지 넓힌 빌 추측은 열려 있었어요. 은행가 앤드루 빌(Andrew Beal)이 1993년 내놓은 문제로, 미국수학회가 증명이나 반례에 100만 달러 상금을 걸어 두고 있어요.

**이번엔 뭐가 달라졌어?**

원고 「빌 추측과 3차 소수(Beal's conjecture and primes of order three)」는 45쪽이에요. 정리 1.1이 빌 추측이고, 지수가 같은 경우가 곧 페르마 정리의 '새 증명'이 된다고 밝혔어요. 나겔–융그렌 방정식(양의 정수)과 유리수 위의 부호 있는 카탈랑 방정식도 풀었다고 했어요. 도구는 12월 12일 abc 추측·확장 리만 가설 원고에서 쓴 '산술 텐서 기하(arithmetic tensor geometry)'를 더 밀어붙인 것이에요. 거슬러 올라가면 11월 24일 행렬 곱셈 원고에서 나온 '텐서의 유클리드 기하'가 정수론으로 건너온 셈이에요.

OpenAI 연구자 댄 로버츠(Dan Roberts)는 "수학 저장소에 사소한 업데이트를 했다"고만 적었어요.

**어디까지 믿어도 돼?**

Lean 안내 문서에 따르면 형식화된 것은 빌 추측과 거기서 나오는 페르마 정리의 진술·증명이고, Lean 증명은 원고의 증명과 다른 길을 탔다고 해요. 나머지 세 원고의 주요 결과는 형식화 범위에 없어요. 12월 12일 결과는 MIT 서덜랜드가 외부에서 Lean 검사를 돌렸지만, 이번 빌 증명은 아직 외부 검사 기록도, 사람 수학자의 검토 의견도 나오지 않았어요.
