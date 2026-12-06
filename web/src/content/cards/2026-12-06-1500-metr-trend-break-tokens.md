---
title: "METR \"오픈AI 손실 급락, 능력 지수엔 안 보이는 이유는 토큰 활용\""
date: 2026-12-06T15:00:00+09:00
category: models
post: 2026-12-06-1500-metr-trend-break-tokens-summary
sources:
  - name: METR — OpenAI perplexity shows a trend break, but we don't see this in agentic capability measures like ECI and MCI
    url: https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/
    published: 2026-12-05T08:00:00+00:00
  - name: METR — Interpreting a recent acceleration in pretraining loss (배경)
    url: https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/
  - name: OpenAI — Perplexity and intelligence (배경)
    url: https://openai.com/index/perplexity-and-intelligence
    published: 2026-11-22T00:00:00+00:00
figure:
  src: https://metr.org/assets/images/possible-explanation-for-trend-break-discrepancies/effective-log-ppl-openai-eci-model-eci-over-time.webp
  alt: "오픈AI 모델의 ECI를 퍼플렉시티 몫(아래 노란 영역)과 출력 토큰 몫(위 파란 영역)으로 나눈 시간별 그래프. GPT-3.5부터 GPT-6 아스트라까지"
  caption: "METR 추정 모델이 나눈 오픈AI 모델별 능력 지수(ECI)의 두 몫. 추론 모델 등장 뒤엔 토큰 몫이, 2026년엔 퍼플렉시티 몫이 커짐"
  credit: METR
  url: https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/
  width: 2400
  height: 1589
---

AI 평가 기관 METR가 "오픈AI 모델의 퍼플렉시티는 2026년 들어 급격히 좋아졌는데 왜 능력 지수는 꾸준히만 오르나"라는 물음에 가능한 답을 내놨어요. 모델이 여러 토큰을 써서 추론하는 능력의 발전 속도가 상대적으로 느려져, 사전학습 쪽 가속을 상쇄했을 수 있다는 것. 12월 5일 올린 연구 노트로, METR 스스로 "덜 다듬은" 분석이라고 밝혔어요.

**무엇이 어긋나 있었어?**

퍼플렉시티(perplexity)는 모델이 다음 글자를 얼마나 덜 헷갈리며 맞히는지 재는 값으로, 낮을수록 좋아요. 오픈AI는 11월 22일 이 값을 "모델 IQ에 가장 가까운 근사치"라며 내부 수치를 공개했고, METR는 11월 24일 그 손실이 2026년 초부터 예전보다 약 7배 빨리 떨어지고 있다고 정리했어요. 그런데 여러 벤치마크를 묶은 에포크 능력 지수(ECI)와 METR 능력 지수(MCI)에는 그런 꺾임이 없었는데요. AI 연구 가속을 알아채야 하는 입장에서 지표끼리 말이 다른 건 걱정거리라고 METR는 적었어요.

**토큰 활용이 뭐가 다른데?**

METR는 능력을 둘로 나눴어요. 토큰 하나를 낼 때 하는 계산의 질(토큰 안 실력)과, 여러 토큰에 걸쳐 생각을 이어 가는 능력(토큰 사이 실력, 즉 추론)이에요. 앞의 것은 퍼플렉시티로, 뒤의 것은 벤치마크에서 모델이 쓰는 평균 출력 토큰 수로 어림했어요. 오픈AI 모델 15개에 맞춘 단순 식은 퍼플렉시티가 0.05 낮아지거나 출력 토큰이 4.2배 늘 때 ECI가 10점 오른다고 봐요. 이 식으로 보면 o1 같은 추론 모델이 나올 때는 퍼플렉시티가 제자리인 채 토큰 몫이 능력을 끌어올렸고, 최근엔 반대로 퍼플렉시티 몫이 커지고 토큰 몫은 상대적으로 줄었다는 그림이에요. 앤트로픽 모델은 두 몫의 비중이 비교적 고르게 움직여, 손실과 능력 지수 모두 매끄러운 것과도 들어맞는다고 해요.

**어디까지 믿어도 돼?**

METR는 출력 토큰 수가 추론의 '질'을 못 잡는 거친 대리 지표라 최신 모델의 추론 실력을 낮게 볼 수 있다고 했어요. 앞으로도 ECI에 꺾임이 없을 거라는 뜻은 아니며, 두 몫이 함께 빨라지면 훨씬 강한 모델이 곧 나올 수도 있다고 덧붙였어요. 그래서 사후학습 쪽 능력을 깔끔하게 재는 벤치마크가 필요하다는 게 노트의 결론이에요.
