---
title: "MIT 서덜랜드, OpenAI 리만·abc Lean 증명 외부 검사 \"통과\""
date: 2026-12-13T21:00:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
tweet:
  author: Abhishek Saha
  handle: ObhishekSaha
  text: "I spent part of my 10-hour flight trying to make sense of OpenAI's ERH preprint. The manuscript itself is about 150 pages long, but that is misleading: it relies heavily on theorems from two other AI-generated preprints, Adelic Comparison for Tensors and Hodge Filtrations (over… https://t.co/nw8EcGWN1T"
  url: https://x.com/ObhishekSaha/status/2132028542888071474
sources:
  - name: "Andrew Sutherland (MIT) — The extended Riemann hypothesis: verification status"
    url: https://math.mit.edu/~drew/erh/
    published: 2026-12-12T21:00:00+00:00
  - name: "Andrew Sutherland (MIT) — The abc conjecture: verification status"
    url: https://math.mit.edu/~drew/abc/
    published: 2026-12-12T21:39:00+00:00
  - name: X (@ObhishekSaha)
    url: https://x.com/ObhishekSaha/status/2132028542888071474
    published: 2026-12-13T08:23:10+00:00
  - name: The Decoder — Math professor calls OpenAI's new extended Riemann hypothesis proof "a psychedelic dream conjured up by a superhuman AI"
    url: https://the-decoder.com/math-professor-calls-openais-new-extended-riemann-hypothesis-proof-a-psychedelic-dream-conjured-up-by-a-superhuman-ai/
    published: 2026-12-13T11:22:52+00:00
---

OpenAI가 12월 12일 올린 확장 리만 가설(ERH)과 abc 추측의 Lean 형식 증명이 첫 외부 검사를 통과했어요. MIT 수학자 앤드루 서덜랜드(Andrew Sutherland)가 클로드 코드로 검사를 돌려 결과를 공개했는데요. 확장 리만 가설은 모든 검사를, abc 추측은 네 문제 중 세 개가 모든 검사를 통과했어요. 오늘 오전 카드에서 "외부에서 검사기를 돌려 본 결과는 아직"이라고 썼던 바로 그 관문이에요.

**무엇을 검사했나**

서덜랜드의 검사 기록에 따르면 확장 리만 가설 증명은 Lean 모듈 1,081개, 약 20만 줄이고 수학 라이브러리 Mathlib 말고는 아무것도 가져다 쓰지 않아요. 네트워크를 끊은 상자 안에서 빌드하고, Lean 커널과 별도 검사기(lean4lean)로 모듈 2,008개를 하나하나 다시 돌렸더니 모두 통과했어요. 정리마다 Lean이 기본으로 쓰는 공리 세 개 말고 몰래 끼워 넣은 가정도 없었고요. abc 쪽에서는 고전적 abc와 명시적 상한을 준 '효과적 abc'가 통과했고, 부수 결과 하나('최소 4항 예외')만 진술 비교 검사에서 걸렸어요. 서덜랜드는 원인이 진술이 아니라 보조 명제의 증명 항이 두 파일에서 다르게 만들어진 데 있다고 설명했어요.

**사람 눈에는 어떻게 보이나**

정수론자 아브히섹 사하(Abhishek Saha)는 X에 확장 리만 가설 원고가 150쪽이지만 200쪽·100쪽이 넘는 다른 AI 원고 두 편에 크게 기대고 있다고 썼어요. 알푀게가 클로드와 낸 리만 증명은 사람이 알아볼 수 있는 정수론 위에 서 있었지만, 이번 원고는 OpenAI 모델이 계산 복잡도 논문을 쓰며 만든 낯선 이론에서 나온 것처럼 보인다는 것. 그는 이 증명이 "초인적 AI가 불러낸 환각 같은 꿈처럼 읽힌다"고 했어요.

**어디까지 믿어도 돼?**

서덜랜드 스스로 이 검사는 OpenAI가 Lean으로 적은 진술이 증명됐는지만 본다고 못 박았어요. 그 진술이 원고가 주장하는 정리와 정확히 같은지는 별개 문제라는 것. 클레이 수학연구소도 리만 증명 때 형식 검증만으로는 부족하고 사람의 이해가 필요하다고 밝혔던 만큼, 사하의 말처럼 사람이 따라갈 수 있는 설명이 다음 과제예요.
