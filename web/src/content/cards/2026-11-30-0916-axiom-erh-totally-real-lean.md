---
title: "액시엄, 확장 리만 가설 Lean 증명…'세 정리 가정' 조건부"
date: 2026-11-30T09:16:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
sources:
  - name: X (@axiommathai)
    url: https://x.com/axiommathai/status/2127116318730235913
    published: 2026-11-29T19:03:44+00:00
  - name: GitHub — AxiomMath/erh-totally-real (README)
    url: https://github.com/AxiomMath/erh-totally-real
    published: 2026-11-29T19:03:44+00:00
  - name: GitHub — AxiomMath/RamanujanPetersson (README)
    url: https://github.com/AxiomMath/RamanujanPetersson
    published: 2026-11-29T19:03:44+00:00
  - name: X (@CarinaLHong)
    url: https://x.com/CarinaLHong/status/2127117208589574409
    published: 2026-11-29T19:07:17+00:00
  - name: arXiv — Zero-free half-planes for Hecke L-functions over number fields and Quasi-Riemann Hypothesis (배경)
    url: https://arxiv.org/abs/2610.26835
  - name: 위키백과 — Ramanujan–Petersson conjecture (배경)
    url: https://en.wikipedia.org/wiki/Ramanujan%E2%80%93Petersson_conjecture
  - name: GitHub — lsernau/grh-lean (배경)
    url: https://github.com/lsernau/grh-lean
tweet:
  author: Axiom
  handle: axiommathai
  text: "🚨🚨🚨Axiom has proved two results: (1) Extended Riemann Hypothesis (RH for Dedekind zeta functions) of totally real and CM fields; and (2) a new route to the generalized Ramanujan–Petersson conjecture using the Weil conjectures, both in Lean. Expository videos / blogs to come."
  url: https://x.com/axiommathai/status/2127116318730235913
---

AI 수학 스타트업 액시엄(Axiom)이 11월 29일(미국 시각), 리만 가설을 '수체'로 넓힌 확장 리만 가설(Extended Riemann Hypothesis, ERH)의 일부를 Lean으로 증명했다고 발표했어요. 다만 저장소 README를 보면 이 증명은 **이미 출판된 정리 세 개를 증명 없이 가정(공리)으로 깔고 선** 조건부 증명이에요.

**확장 리만 가설이 뭐야?**

리만 가설은 리만 제타 함수의 '의미 있는' 영점이 모두 실수부 1/2인 직선 위에 있다는 추측이에요. 소수가 얼마나 고르게 퍼져 있는지와 바로 이어지는 문제인데요. 수학자들은 이 질문을 정수 대신 √2 같은 수를 덧붙인 더 큰 수 체계(수체)로 넓혀 왔어요. 수체마다 붙는 제타 함수가 데데킨트 제타 함수(Dedekind zeta function)이고, 그 영점도 같은 직선 위에 있다는 게 확장 리만 가설이에요. 이 사이트가 정리해 온 대로 지난주엔 레벤트 알푀게(Levent Alpöge)가 Claude와 함께 만든 리만 가설·디리클레 L-함수 일반화 리만 가설(GRH) 증명이 Lean 검사를 통과했어요. 이번 건 그 다음 단계, 수체 쪽으로 한 걸음 넓힌 셈이에요.

**이번엔 어디까지야?**

대상은 모든 수체가 아니라 '완전 실수체(totally real field)'와 'CM체'라는 두 종류예요. README는 이런 수체의 데데킨트 제타 함수와 관련 L-함수가 실수부 1/2보다 큰 곳에 영점이 없다는 정리 7개를 Lean으로 적었다고 밝혔어요. 액시엄 창업자 캐리나 홍(Carina Hong)은 자사의 큐어턴·토너(Cureton–Thorner) 영점 없는 영역 결과에 알푀게와 Claude의 논증을 더해 증명했다고 썼어요. 두 번째 결과는 라마누잔–페테르손 추측이에요. 들리뉴(Deligne)가 1974년 베유 추측으로 증명한 정리를 Lean으로 옮기면서, 홍에 따르면 들리뉴와 다른 경로를 찾았다고.

**어디까지 믿어도 돼?**

가정으로 둔 세 정리는 위안·장(Yuan·Zhang)의 '평균 콜메즈 추측'(2018), 다스굽타·카크데(Dasgupta·Kakde)의 브루머–스타크 추측(2023), 그리고 아직 arXiv 원고인 다스굽타 외 3인의 후속 결과예요. 저장소는 이 셋을 증명하지 않는다고 스스로 적었어요. 그러니까 "Lean이 확인했다"는 말은 '이 셋이 맞다면 결론이 따라 나온다'까지예요. 사람용 설명 글과 외부 수학자의 검토는 아직 없고, 액시엄은 해설 영상·블로그를 곧 내겠다고만 했어요.
