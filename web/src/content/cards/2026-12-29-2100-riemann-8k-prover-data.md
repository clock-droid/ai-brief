---
title: "리만 가설 Lean 증명을 교재로…큐원 증명 성공률 39%→70%"
date: 2026-12-29T21:00:00+09:00
category: models
sources:
  - name: "arXiv — Riemann-8K: Mining a Riemann Hypothesis Formalization for High-Quality Verified Training Data"
    url: https://arxiv.org/abs/2612.32252
    published: 2026-12-19T00:00:00+00:00
  - name: AI타임스 — 리만 가설 증명 코드로 AI 학습...큐원 수학 증명 성공률 39%→70%
    url: https://www.aitimes.com/news/articleView.html?idxno=218984
    published: 2026-12-29T09:00:00+00:00
  - name: arXiv — Does a Trivially True Predicate Invalidate a Kernel-Checked Proof? (알푀게 Lean 증명 감사, 배경)
    url: https://arxiv.org/abs/2611.37492
---

AI가 만든 리만 가설 증명 코드가 다른 AI의 수학 교재가 됐어요. 상하이교통대 등 연구진이 12월 19일 arXiv에 공개한 'Riemann-8K' 데이터셋으로 오픈 모델 큐원(Qwen)을 학습시키자, 고교 수학 경시대회 수준의 증명 벤치마크 miniF2F에서 네 번 시도해 한 번이라도 맞히는 비율이 39.34%에서 70.49%로 올랐다고 해요.

**어떻게 만든 데이터야?**

재료는 레벤트 알푀게(Levent Alpöge)가 11월 클로드와 함께 공개한 리만 가설 증명의 Lean(증명을 컴퓨터로 검사하는 언어) 라이브러리예요. 1,700만 줄이 넘는데요. 연구진은 이 안의 증명을 원하는 단계까지 다시 돌려, 그 시점에 증명해야 할 목표와 쓸 수 있는 사실을 뽑아 연습 문제로 바꿨어요. 교사 모델 네 개가 답을 쓰고 Lean이 원래 명제와 맞는지 검사해 통과한 것만 남기니, 정리 4,139개에서 풀이 8,058개가 나왔어요. 사람이 문제를 만들고 채점할 필요 없이, 거대한 검증된 증명 하나가 문제집 겸 정답지가 된 것.

**얼마나 좋아졌어?**

오픈 모델 세 개를 학습시켜 공개 벤치마크 네 개로 쟀더니, 12가지 비교 모두에서 학습 후 한 번 시도가 학습 전 네 번 시도보다 나았다고 해요. 대학 학부 수준의 ProofNet에서도 8.60%에서 22.04%로 올랐어요. 늘어난 성적의 4분의 3 이상은 학습 전엔 네 번 다 틀리던 정리에서 나왔다고.

**어디까지 믿어도 돼?**

연구진 자체 측정이고 동료 검토 전이에요. 재료가 된 리만 가설 증명의 타당성을 두고는 따로 논쟁이 있는데, 이 데이터는 Lean이 통과시킨 개별 풀이를 쓰는 것이라 학습 효과 자체와는 다른 문제예요. 39.34%→70.49%는 큐원3.8-27B(Qwen3.8-27B)로 잰 숫자예요.
