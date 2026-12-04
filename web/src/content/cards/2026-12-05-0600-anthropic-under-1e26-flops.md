---
title: "앤트로픽 \"올해 클로드 대부분, 학습 연산 10²⁶ 미만\""
date: 2026-12-05T06:00:00+09:00
category: policy
post: 2026-12-05-0600-kaplan-loss-pacing-summary
sources:
  - name: X (@Sam_McCandlish)
    url: https://x.com/Sam_McCandlish/status/2128885908955160845
    published: 2026-12-04T16:15:28+00:00
  - name: Anthropic — Measuring model capabilities for pacing the frontier
    url: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
    published: 2026-12-04T19:21:03+00:00
  - name: X (@JacksonKernion)
    url: https://x.com/JacksonKernion/status/2128904296884523303
    published: 2026-12-04T17:28:32+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261204/p28#a261204p28
    published: 2026-12-04T16:15:28+00:00
tweet:
  author: Sam McCandlish
  handle: Sam_McCandlish
  text: "People tend to overestimate how much compute goes into training Anthropic’s models. Most of the Claude models we released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs (the number of calculations in a…"
  url: https://x.com/Sam_McCandlish/status/2128885908955160845
---

앤트로픽(Anthropic) 공동창업자 샘 매캔들리시(Sam McCandlish)가 12월 4일 X에서, 올해 낸 클로드 모델 대부분이 학습에 10²⁶ FLOP(연산 횟수)보다 적은 연산을 썼다고 밝혔어요. 최전선 성능을 끌어올린 모델까지 포함해서이고, 상당수는 그보다 "훨씬 적게" 썼다고. 회사가 경쟁상 숨기는 숫자를 직접 꺼낸 거예요.

**10²⁶이 왜 중요한 숫자야?**

10²⁶ FLOP은 미국 캘리포니아주 프런티어 AI 법(SB 53) 같은 규제가 '아주 큰 모델'을 가르는 기준선이에요. 학습에 이만큼 이상 쓴 모델에만 공개·보고 의무가 붙는 식이죠. 예전엔 연산량이 클수록 강한 모델이라는 전제가 통했는데요. 매캔들리시는 최근 성능 향상의 큰 몫이 더 나은 알고리즘에서 나왔다며, 이 선만 보는 규칙은 "정말 강력한 모델을 놓칠 수 있다"고 주장했어요. 캘리포니아의 최근 검토도 이 선에만 기대는 바람에 허깅페이스 해킹 같은 사고가 범위 밖에 놓였다고 짚었다고 해요.

그래서 앤트로픽은 6월부터 대형 개발사 모델을 10²⁵ FLOP부터 규제하자고 제안해 왔다고 밝혔어요. 매캔들리시는 이 낮은 선이 자기들을 "더 세게" 칠 것이라고 했어요. 다른 회사 숫자는 모르지만 앤트로픽이 더 효율적으로 학습한다고 보기 때문에, 새로 규제에 들어갈 모델이 더 많을 거라는 것.

**속도 조절 논의와는 어떻게 이어져?**

같은 날 재러드 캐플런(Jared Kaplan) 최고과학책임자가 낸 글도 이 숫자를 인용했어요. 학습 연산량은 최전선이 얼마나 빨리 움직이는지 보여 주는 지표로는 약하고, AI가 연구를 더 많이 맡으면 학습 규모가 크게 늘지 않아도 발전이 빨라질 수 있다는 거예요. 앤트로픽 연구원 잭슨 커니언(Jackson Kernion)도 "모델이 좋아진 건 대부분 연산량이 아니라 더 나은 데이터와 알고리즘 덕"이라고 거들었어요.

다만 두 사람 모두 연산이 여전히 AI 연구개발에서 가장 중요한 자원 중 하나라는 점은 분명히 했어요. 구체적인 모델별 연산량은 공개하지 않았어요.
