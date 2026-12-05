---
title: "OpenAI, 4차원 매끄러운 푸앵카레 추측 반증했다고 주장"
date: 2026-12-05T15:00:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
sources:
  - name: X (@danintheory)
    url: https://x.com/danintheory/status/2129019545725829150
    published: 2026-12-05T01:06:29+00:00
  - name: OpenAI Math — Exotic four-spheres and the smooth Poincaré conjecture (family 381)
    url: https://github.com/openai/math/blob/main/CONTENTS.md#family-381
    published: 2026-12-05T01:06:29+00:00
  - name: OpenAI Math — 업데이트 기록 (12월 4일)
    url: https://github.com/openai/math/blob/main/history.md
  - name: OpenAI Math — Lean 형식화 범위 (381)
    url: https://github.com/openai/math/blob/main/lean/docs/381.md
  - name: OpenAI Math — README
    url: https://github.com/openai/math/blob/main/README.md
  - name: Wikipedia — Generalized Poincaré conjecture (배경)
    url: https://en.wikipedia.org/wiki/Generalized_Poincar%C3%A9_conjecture
tweet:
  author: Dan Roberts
  handle: danintheory
  text: "We made an exotic update to our math repo. https://github.com/openai/math/blob/main/CONTENTS.md#family-381"
  url: https://x.com/danintheory/status/2129019545725829150
---

OpenAI가 12월 4일(미국 시간) 수학 원고 저장소에 '매끄러운 4차원 푸앵카레 추측은 거짓'이라는 결과를 올렸어요. 내부 모델이 쓴 원고 6편이 '이국적 4차원 구(exotic four-sphere)'를 두 가지 방법으로 만들었다고 하고, 반증 자체는 Lean으로 형식화했다고 밝혔어요. 다만 외부 수학자의 검증은 아직 나오지 않아 "반증했다고 주장"하는 단계예요.

**매끄러운 푸앵카레 추측이 뭐야?**

구와 '구별할 수 없는' 도형이 정말 구인지를 묻는 질문이에요. 늘이고 구부리는 것만 허락하면(위상) 모든 차원에서 답이 나왔는데요. 3차원은 페렐만(Perelman)이 2003년, 4차원은 프리드먼(Freedman)이 1982년에 풀었어요. 그런데 매끈한 곡면처럼 미분이 되는 구조까지 같아야 한다고 따지면(매끄러운 판) 이야기가 달라져요. 7차원에서는 위상으로는 구인데 매끄러운 구조가 다른 '이국적 구'가 1950년대에 이미 나왔고, 4차원만 여태 답이 없었어요. 저차원에서 마지막으로 남은 경우였던 것.

**이번엔 뭐가 달라졌어?**

OpenAI 원고는 그 4차원에서 '이국적 구'를 실제로 만들었다고 주장해요. 한 갈래는 매듭 이론의 도구인 호바노프 호몰로지(Khovanov homology)로, 다른 갈래는 비가환 모노폴(nonabelian monopole) 개수 세기로 표준 4차원 구와 구별했다고 해요. 한 원고는 이런 구가 무한히 많다고, 다른 원고는 그중 하나의 '야마베 불변량'이 정확히 -8√2π라고 계산했다고 밝혔어요. 4차원 구 안에서 매끄럽게는 풀리지 않는 2차원 구 매듭을 만들어 '매끄러운 풀림 추측'도 반증했다고 주장했어요. OpenAI 과학자 댄 로버츠(Dan Roberts)는 X에 "이국적인(exotic) 업데이트"라고 썼어요.

**어디까지 믿어도 돼?**

OpenAI는 Lean 증명이 원고의 논증과 다르다고 스스로 밝혔어요. Lean 쪽은 모노폴 개수만으로 표준 구와 미분동형이 아님을 직접 보였고, 야마베 불변량 계산 같은 나머지 결과는 형식화 범위에 들지 않아요. 저장소는 원고들을 "다듬은 논문이 아니라 가공 전 연구 데이터"로 봐 달라고 했고, 형식화가 없는 결과엔 문제가 있을 수 있다고 적었어요. Lean 증명이 맞더라도, 그 안에 쓰인 정의와 전제가 수학자들이 말하는 추측과 정확히 같은지가 다음에 확인할 대목이에요.
