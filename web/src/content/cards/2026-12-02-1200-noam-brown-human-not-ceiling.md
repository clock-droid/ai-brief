---
title: "노엄 브라운 \"인간 성능은 천장이 아니다…수학에서 보여\""
date: 2026-12-02T12:00:00+09:00
category: models
sources:
  - name: X (@polynoamial)
    url: https://x.com/polynoamial/status/2127818010006290451
    published: 2026-12-01T17:32:01+00:00
  - name: X (@jdlichtman) — 인용된 원 글
    url: https://x.com/jdlichtman/status/2127576567090188736
    published: 2026-12-01T01:32:36+00:00
  - name: X (@fchollet) — 2026년 3월 글
    url: https://x.com/fchollet/status/2038069775969218790
    published: 2026-03-29T01:44:34+00:00
  - name: OpenAI Math — 공개 이력(history), 텐서 논문 묶음 배경
    url: https://github.com/openai/math/blob/main/history.md
    published: 2026-11-25T00:18:47+00:00
tweet:
  author: Noam Brown
  handle: polynoamial
  text: "There's a widespread perception that because LLMs are trained on human data, they can only imitate or interpolate human performance. In truth, human performance is not the ceiling, and we're seeing that clearly in math."
  url: https://x.com/polynoamial/status/2127818010006290451
---

OpenAI 연구자 노엄 브라운(Noam Brown)이 12월 1일 X에서 "인간 성능은 천장이 아니다"라며, 그 사실이 수학에서 분명히 보이고 있다고 주장했어요. 대형언어모델(LLM)은 사람이 쓴 데이터로 배우니 사람을 흉내 내거나 그 사이를 메우는 데 그칠 거라는 통념을 정면으로 반박한 것.

브라운이 인용한 건 수학자 재러드 리크트먼(Jared Lichtman)의 글이에요. 리크트먼은 OpenAI의 텐서 논문이 AI가 수학의 '볼록 껍질(convex hull)' 바깥에서 이론을 세운 첫 사례일 수 있다는 공감대가 생기고 있다고 썼어요. 볼록 껍질은 점들을 모두 감싸는 가장 작은 볼록한 울타리예요. 사람이 이미 해 놓은 결과들을 점으로 보면, 그 울타리 안에서 섞고 메우는 게 '흉내'이고, 바깥으로 나가는 게 새 이론이라는 비유예요. 이 논문은 80쪽 넘게 텐서에서 숨은 기하 구조가 나오는 틀을 세우고, 뒤따른 논문들이 이 틀을 응용했어요.

브라운은 이어 케라스(Keras) 개발자 프랑수아 숄레(François Chollet)에게 지난 6개월이 생각을 바꿨는지 물었어요. 숄레는 3월에 도구를 쓰는 가장 똑똑한 사람들의 집단이 이미 풀 수 있는 문제의 한계에 매우 가깝다고 썼거든요. 다만 '볼록 껍질 밖'이라는 평가는 리크트먼이 전한 공감대이고, 숄레의 답은 아직 나오지 않았어요.
