---
title: "METR \"퍼플렉시티 꺾임과 능력 지수 엇갈림\" 요약"
date: 2026-12-06T15:00:00+09:00
category: models
format: 원문 요약
summary:
  - "METR는 오픈AI 퍼플렉시티가 2026년 급락했는데도 ECI·MCI 능력 지수에 꺾임이 없는 이유로, 여러 토큰을 활용하는 추론 능력의 발전이 상대적으로 느려졌을 가능성을 제시했어요."
  - "퍼플렉시티와 평균 출력 토큰 두 값으로 ECI를 맞춘 단순 식은 GPT-5.4까지로 학습해 이후 모델을 오차 2.7점으로 맞혔고, 시간 추세만 쓴 직선(7.7점)보다 나았다고 해요."
  - "METR는 출력 토큰 수가 추론의 질을 못 잡는 거친 지표라는 한계를 강조하며, 앞으로 능력 지수에도 꺾임이 나타날 수 있다고 했어요."
sources:
  - name: METR — OpenAI perplexity shows a trend break, but we don't see this in agentic capability measures like ECI and MCI
    url: https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/
    published: 2026-12-05T08:00:00+00:00
  - name: METR — Interpreting a recent acceleration in pretraining loss (배경)
    url: https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/
  - name: OpenAI — Perplexity and intelligence (배경)
    url: https://openai.com/index/perplexity-and-intelligence
    published: 2026-11-22T00:00:00+00:00
  - name: Anthropic — Measuring capabilities and pacing the frontier (배경)
    url: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
figure:
  src: https://metr.org/assets/images/possible-explanation-for-trend-break-discrepancies/effective-log-ppl-openai-eci-model-eci-bars.webp
  alt: "GPT-3.5부터 GPT-6 아스트라까지 오픈AI 모델별 ECI 추정치를 퍼플렉시티 몫(노랑)과 출력 토큰 몫(파랑)으로 쌓은 막대그래프와 실제 ECI 점"
  caption: "오픈AI 모델별 ECI 추정 몫. 추론 모델(o1 이후)에서 토큰 몫이 커지고, GPT-4.5·4.1 같은 비추론 모델은 토큰 몫이 작음"
  credit: METR
  url: https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/
  width: 2400
  height: 1280
---

AI 평가 기관 METR의 메건 키니먼트(Megan Kinniment)·마니시 셰티(Manish Shetty)·브라이언 굿리치(Brian Goodrich)가 12월 5일 연구 노트를 냈어요. 제목 그대로, 오픈AI의 퍼플렉시티에는 뚜렷한 추세 꺾임이 있는데 에이전트 능력 지수에는 왜 없는지 설명해 보려는 글이에요. METR 노트는 정식 연구 글보다 검토를 덜 거친 중간 결과이고, METR 전체의 견해가 아닐 수도 있다고 밝혀 두었어요.

**출발점: 두 지표가 다른 말을 한다**

퍼플렉시티(perplexity)는 사전학습만 마친 기본 모델이 다음 글자를 얼마나 잘 맞히는지 재는 값이에요. 낮을수록 잘 맞히는 것이고, 오픈AI는 이를 "모델 IQ에 가장 가까운 근사치"라고 불렀어요. METR는 앞선 글(11월 24일)에서 오픈AI 모델의 이 값이 2026년 초부터 이전보다 약 7배 빨리 떨어지고 있다고 정리했는데요.

그렇다면 능력 시험 점수도 비슷하게 빨라져야 자연스러워요. 그런데 여러 벤치마크를 하나의 척도로 묶은 에포크 능력 지수(ECI, Epoch Capability Index)와 METR 능력 지수(MCI)는 그 시점에 꺾이지 않았어요. 저자들은 갑작스러운 AI 연구 가속을 재고 알아채려는 입장에서 지표끼리 엇갈리는 건 "다소 우려스럽다"고 했어요.

**두 갈래로 나눈 실력**

저자들은 모델의 실력을 거칠게 둘로 나눴어요.

- **토큰 안 실력**: 토큰 하나를 낼 때 할 수 있는 계산의 질. 기본 모델의 로그 퍼플렉시티로 어림해요.
- **토큰 사이 실력**: 여러 토큰을 써서 과제를 풀어 가는 능력, 곧 추론. 추론·에이전트 벤치마크에서 모델이 스스로 쓰는 평균 출력 토큰 수로 어림해요.

뒤의 대리 지표는 "훨씬 흔들리는" 것이라고 저자들 스스로 인정해요. 토큰을 얼마나 많이 쓰는지는 보지만 얼마나 잘 쓰는지는 못 보기 때문이에요. 토큰 효율을 높인 최신 모델일수록 실력을 낮게 잡힐 수 있다는 것. 그래도 추론 모델 등장과 맞물려 실제로 출력 토큰이 크게 늘었고, 토큰이 많을수록 토큰 사이에서 하는 계산이 많다는 건 기계적으로도 그럴듯하다고 봤어요. 실제로 o1은 퍼플렉시티가 GPT-4o와 같은데도 추론이 필요한 과제에서 더 잘했고 토큰을 훨씬 많이 썼어요.

**두 값으로 ECI를 맞춰 보니**

두 값을 놓고 오픈AI 모델의 궤적을 그리면 두 번 '급커브'가 보여요. 한 번은 추론 모델을 내기 시작했을 때, 또 한 번은 2025년 말~2026년 초예요. 저자들은 단순한 직선 식(ECI = α − β×로그 퍼플렉시티 + γ×log₁₀(토큰/3,000))을 오픈AI 모델 15개에 맞췄어요. 결과는 퍼플렉시티 0.05 하락이나 출력 토큰 4.2배 증가가 각각 ECI 약 10점에 해당한다는 것이에요.

이 식으로 ECI를 두 몫으로 쪼개면, 추론 모델이 나올 때는 퍼플렉시티가 정체된 사이 토큰 몫이 빠르게 커졌고, 최근에는 퍼플렉시티 몫이 가속하는 대신 토큰 몫은 상대적으로 줄었어요. 두 효과가 겹쳐 겉으로는 ECI가 꾸준히만 오른 것처럼 보였다는 설명이에요.

식이 아무 데이터에나 맞는 건 아닌지도 확인했어요. 입력을 모델끼리 무작위로 섞으면 설명력이 떨어졌고(둘 다 섞으면 R² 중앙값 0.10), GPT-5.4까지로만 맞춘 뒤 그 이후 모델을 예측하니 오차가 2.7점이었어요. 같은 12개 모델로 출시일만 넣은 직선을 그었을 때 오차는 7.7점이었고요.

**앤트로픽에 대 보면**

글을 쓰는 사이 앤트로픽이 자사 사전학습 손실 수치를 공개해, 같은 방법을 적용했어요. 앤트로픽 손실 곡선엔 오픈AI만큼 뚜렷한 최근 꺾임이 없고, ECI·MCI도 매끄러워요. 그렇다면 출력 토큰도 매끄럽게 변했어야 하는데, 실제로 오픈AI처럼 두 번 급하게 꺾이지 않았다고 해요. 다만 앤트로픽은 손실과 토큰 수가 서로 많이 얽혀 있어 두 몫을 가려내기 더 어렵고, 추정 구간이 훨씬 넓다고 했어요. 저자들은 이를 방법론의 "대략적인 상식 점검" 정도로 봤어요.

**저자들이 남긴 단서**

결론은 조심스러워요. 퍼플렉시티로는 잘 안 잡히는 '여러 토큰을 잘 쓰는 능력'의 변화가 엇갈림을 설명할 "꽤 그럴듯한" 방법이지만, 작업이 "엉성하게" 이뤄졌고 다른 설명도 가능하다고 했어요. 특히 토큰을 더 쓰지 않고도 더 잘 추론하게 되는 발전은 이 지표가 놓칠 수밖에 없다고 짚었어요.

또 지금 ECI·MCI에 꺾임이 없다는 게 앞으로도 그렇다는 뜻은 아니라고 강조했어요. 저자들의 말로는 "두 '몫' 모두의 성장 속도가 빨라져 가까운 미래에 훨씬 더 유능한 모델이 나오는 것도 전적으로 가능해 보인다"는 것. 그래서 사전학습 능력에는 사고 과정 없이 지식·추론을 재는 시험(NCKI·NCRI)이 있듯, 사후학습 쪽 능력을 깔끔하게 재는 벤치마크가 있으면 좋겠다고 했어요. 예전 모델을 다시 돌려 볼 수 있게 해 주는 것도 도움이 된다고 각주에 적었어요.
