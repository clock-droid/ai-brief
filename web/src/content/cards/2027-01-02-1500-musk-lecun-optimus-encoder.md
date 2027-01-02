---
title: "머스크 \"옵티머스 지능은 대부분 인코더에\"…르쿤과 구조 문답"
date: 2027-01-02T15:00:00+09:00
category: robotics
post: 2027-01-02-1500-optimus-gen3-autonomy-debate-roundup
sources:
  - name: X (@elonmusk) — 인코더·작은 트랜스포머 설명
    url: https://x.com/elonmusk/status/2139054172116840614
    published: 2027-01-01T17:40:30.994000+00:00
  - name: X (@elonmusk) — 50ms마다 영상 압축
    url: https://x.com/elonmusk/status/2139032942047318245
    published: 2027-01-01T16:16:09.351000+00:00
  - name: X (@ylecun) — 어떤 구조로 돌아가나
    url: https://x.com/ylecun/status/2139020542518735317
    published: 2027-01-01T15:26:53.073000+00:00
  - name: X (@ylecun) — 합성곱+트랜스포머 추정
    url: https://x.com/ylecun/status/2139033899191734312
    published: 2027-01-01T16:19:57+00:00
  - name: X (@tesla) — 옵티머스 3세대 공개
    url: https://x.com/tesla/status/2138675713834365309
    published: 2026-12-31T16:36:39.508000+00:00
  - name: X (@elonmusk) — FIFA 정상급 발언
    url: https://x.com/elonmusk/status/2138763675439968460
    published: 2026-12-31T22:26:11.189000+00:00
  - name: X (@garymarcus) — 생중계 재현 요구
    url: https://x.com/garymarcus/status/2139070876100305334
    published: 2027-01-01T18:46:53.534000+00:00
  - name: OpenReview — Yann LeCun, A Path Towards Autonomous Machine Intelligence (배경)
    url: https://openreview.net/forum?id=BZ5a1r-kVsf
tweet:
  author: Elon Musk
  handle: elonmusk
  text: "Indeed, credit where it’s due. Convolutional blocks are extremely efficient for the initial semantic video compression steps. Thereafter, a series of small transformers with extremely high intelligence density are needed. The vast majority of the intelligence is on the encoder…"
  url: https://x.com/elonmusk/status/2139054172116840614
---

일론 머스크(Elon Musk)가 1월 1일 X에서, 테슬라 휴머노이드 옵티머스 3세대(Optimus Gen 3)를 움직이는 AI는 "지능 대부분이 인코더 쪽에 있고, 출력을 만드는 자기회귀 트랜스포머는 놀랄 만큼 작다"며 거대 모델과는 전혀 다른 구조라고 밝혔어요. 테슬라가 12월 31일 "원격조종 없는 자율 동작"이라며 축구 영상을 공개한 뒤, 얀 르쿤(Yann LeCun)이 던진 질문에 답한 거예요.

**르쿤이 뭘 물었어?**

르쿤은 오랫동안 단어를 하나씩 이어 붙이는 대형 언어 모델(LLM)로는 물리 세계를 이해하는 로봇을 만들 수 없다고 주장해 온 인물이에요. 한 프랑스 창업자가 "2030년 옵티머스 군단이 노트르담을 새로 짓는 동안 르쿤은 여전히 자기가 옳다고 강연할 것"이라고 비꼬자, 르쿤은 2030년 로봇의 두뇌가 LLM이면 "내가 틀렸다", 세계 모델이면 "내가 옳았다"고 하겠다며 이번 시연은 어떤 구조로 돌아가는지 물었어요.

머스크는 르쿤 말이 "부분적으로 맞다"고 답했어요. 어떤 거대 모델도 로봇을 실시간으로 조종할 만큼 전력·지연 시간이 낮게 돌 수 없다는 것. 진짜 어려운 문제는 방대한 영상 맥락을 의미 단위로 압축해 약 50밀리초(0.05초)마다 처리하고, 관절이 많은 휴머노이드를 움직일 만큼 복잡한 출력을 내는 일이라고 했어요. 르쿤이 "낮은 단계는 합성곱(convolution, 이미지의 작은 영역을 훑어 특징을 뽑는 방식) 블록, 높은 단계는 트랜스포머를 섞었을 것"이라고 추정하자, 머스크가 "공은 인정한다"며 그 구조를 확인한 셈이에요. 머스크는 요즘 큰 모델은 다 멀티모달이니 'LLM'이라는 말은 은퇴시켜야 한다고도 덧붙였어요.

**어디까지 믿어도 돼?**

구조 설명은 머스크의 X 답글뿐이고, 테슬라가 모델 크기나 학습 방식을 공개한 건 아니에요. 머스크는 12월 31일 옵티머스가 "1년쯤 안에 FIFA 정상급 수준으로 축구를 할 것"이라고도 했지만, 자율 동작 자체를 두고는 게리 마커스(Gary Marcus)가 독립된 관객 앞 생중계 재현을 요구하는 등 검증 논쟁이 이어지고 있어요.
