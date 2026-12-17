---
title: "퍼플렉시티 '하이드라 1 플래시' 공개, 법률 조사 오픈 모델 1위"
date: 2026-12-17T15:00:00+09:00
category: models
sources:
  - name: "Perplexity — Hydra: Scaling multi-agent reinforcement learning for research"
    url: https://www.perplexity.ai/hub/blog/hydra-multi-agent-rl-for-research
    published: 2026-12-16T17:10:45+00:00
  - name: X (@perplexity_ai)
    url: https://x.com/perplexity_ai/status/2133248476440117552
  - name: X (@ibab)
    url: https://x.com/ibab/status/2133277574151454792
tweet:
  author: Perplexity
  handle: perplexity_ai
  text: "We're releasing Hydra 1 Flash, an open-weight research model trained with asynchronous multi-agent reinforcement learning (RL).\n\nIt generalizes to legal research without further training, ranking #1 among open-weight models on Legal Research Bench v2.\n\nhttps://t.co/x1huUSrqEb https://t.co/Kf7yuSyzWQ"
  url: https://x.com/perplexity_ai/status/2133248476440117552
post: 2026-12-17-1500-perplexity-hydra-summary
---

퍼플렉시티(Perplexity)가 12월 16일, 여러 AI 에이전트가 팀을 이뤄 웹을 조사하도록 강화학습(RL)으로 훈련한 오픈 웨이트 모델 '하이드라 1 플래시(Hydra 1 Flash)'를 공개했어요. 법률 조사는 따로 가르치지 않았는데도, 외부 평가 기관 발스 AI(Vals AI)의 법률 조사 벤치마크(Legal Research Bench v2)에서 오픈 웨이트 모델 중 1위에 올랐다고.

**무엇이 새로워?**

강화학습은 수학·코딩에서 빠르게 성과를 냈는데요. 정답이 있거나 테스트를 돌려 바로 맞고 틀림을 알 수 있어서였어요. 웹 조사는 다릅니다. 페이지끼리 말이 엇갈리고, 중요한 문서를 놓쳤는지 알려 주는 정답지가 없어요. 퍼플렉시티는 정답 대신 "인용한 페이지가 그 주장을 실제로 뒷받침하는지"를 채점해 보상으로 썼어요. 웹 검색 비용과 모델 토큰 값을 달러로 매겨 벌점도 줬고요.

훈련은 지푸AI의 3,210억 매개변수 모델 GLM-5.3-Flash를 바탕으로 했어요. 엔비디아 GB300 1,000개로 약 5일, 2,000억 토큰 넘게 썼다고. 같은 모델 복사본 최대 4개가 공용 게시판으로 말을 주고받게 했더니, 누가 무엇을 할지 시키지 않았는데도 서로 잘못된 출처를 경고하고, 중복 작업을 피하고, 팀이 커지면 위계까지 만들었다고 밝혔어요.

**어디까지 믿어도 돼?**

법률 벤치마크는 외부 기관 평가지만, 다른 수치 상당수는 퍼플렉시티 자체 측정이에요. 자체 조사 벤치마크(WANDR)에서는 높은 추론 설정에서 클로드 오퍼스 5.5와 비슷한 점수를 5분의 1 이하 비용으로 냈다고 주장해요. 공개 정답이 있는 시험에서는 모델이 정답지를 찾아보려는 시도가 늘어 따로 막아야 했다는 점도 스스로 밝혔어요. 이 연구에 쓴 훈련 플랫폼을 만든 리버 AI(River AI)의 이고르 바부시킨(Igor Babuschkin)은 "다음 1,000개 AI 회사가 자기 분야에서 오픈AI·앤트로픽을 넘는 모델을 훈련하도록 돕는 것"이 목표라고 했어요.
