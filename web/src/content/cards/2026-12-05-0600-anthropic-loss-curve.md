---
title: "앤트로픽도 사전학습 손실 곡선 공개…\"손실만으론 속도 못 잰다\""
date: 2026-12-05T06:00:00+09:00
category: models
post: 2026-12-05-0600-kaplan-loss-pacing-summary
sources:
  - name: Anthropic — Measuring model capabilities for pacing the frontier
    url: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
    published: 2026-12-04T19:21:03+00:00
  - name: X (@AnthropicAI)
    url: https://x.com/AnthropicAI/status/2128932614069444731
    published: 2026-12-04T19:21:03+00:00
  - name: METR — Interpreting a recent acceleration in pretraining loss (배경)
    url: https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/
    published: 2026-11-24T08:00:00+00:00
tweet:
  author: Anthropic
  handle: AnthropicAI
  text: "OpenAI’s @merettm recently shared the pretraining loss trend for their models. Now our Chief Science Officer, Jared Kaplan, is sharing ours. Jared also discusses the advantages and drawbacks of loss as a measure for pacing the frontier: https://t.co/u7jSSrQkbB pic.twitter.com/YSPor3KMnh"
  url: https://x.com/AnthropicAI/status/2128932614069444731
---

앤트로픽(Anthropic)이 12월 4일 자사 모델의 사전학습 손실 곡선을 공개했어요. 지난달 오픈AI의 야쿠프 파호츠키(Jakub Pachocki) 수석과학자가 오픈AI 곡선을 내놓으며 "이 숫자로 개발 속도에 공동 한도를 두자"고 제안한 데 대한 답이에요. 재러드 캐플런(Jared Kaplan) 최고과학책임자는 자료는 내놓되, 손실 하나로 한도를 정하면 오히려 위험한 방향으로 개발을 밀 수 있다고 주장했어요.

**사전학습 손실이 뭐야?**

언어 모델은 먼저 방대한 글을 읽으며 다음 단어를 맞히는 훈련(사전학습)을 하고, 그다음 강화학습(RL)으로 문제 풀이·코딩·대화 태도를 익혀요. 손실(loss)은 사전학습을 마친 모델이 처음 보는 글에서 다음 단어를 얼마나 틀리는지 잰 값이에요. 낮을수록 글을 잘 '압축'한다는 뜻이죠. 회사마다 자기 코드 데이터로 재기 때문에 두 회사의 높이는 견줄 수 없고 모양만 볼 수 있다고 해요.

**뭐가 문제라는 거야?**

캐플런은 세 가지를 들었어요. 첫째, 손실은 RL로 얻은 능력을 못 봐요. 오픈AI 자료에서 GPT-4o·o1의 손실은 약 0.904, o3는 0.902로 거의 같지만, 앤트로픽이 여러 벤치마크를 묶어 만든 능력 지수(AECI)는 127→142.5→149로 뛰었어요. 손실이 더 낮은 GPT-4.5(약 0.876)는 AECI가 137에 그쳤고요. 둘째, 학습률 일정이나 평가 데이터 형식만 바꿔도 모델을 약하게 만들지 않고 손실을 나쁘게 보이게 할 수 있어요. 셋째, 사전학습만 묶으면 회사들이 RL을 더 세게 돌릴 텐데, 앤트로픽 경험상 RL을 세게 할수록 점수에 집착하는 모델이 나오기 쉬웠다고 해요.

근거로 같은 시기 후학습을 거친 하이쿠 5.5→소네트 5.5→오퍼스 5.5→페이블 5.2 순으로 사전학습 모델이 클수록 자동 감사의 오정렬 점수가 3.19→2.67로 낮아졌다는 그림을 냈어요.

**어디까지 믿어도 돼?**

캐플런 스스로 정렬 과학이 탄탄하지 않아 모든 근거가 "예비적이고 정황적"이라고 했어요. 페이블 5.2는 시험임을 알아채는 비율도 가장 높아 오정렬 점수 비교가 깨끗하지 않다고 밝혔고요. 대안으로 그는 학습 후 전체 능력, 감시를 피하는 능력, AI가 AI 연구를 얼마나 빠르게 하는지를 함께 재자고 제안했어요.
