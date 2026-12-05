---
title: "OpenAI 행렬 곱셈 논문, 회로 '초선형 하한'까지 담겼다"
date: 2026-12-06T00:00:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
sources:
  - name: GeekNews — OpenAI 행렬 곱셈 논문에 컴퓨터 과학의 또 다른 난제 해법이 숨어 있었다 (뉴사이언티스트 기사 요약)
    url: https://news.hada.io/topic?id=38416
    published: 2026-12-05T12:32:21+00:00
  - name: New Scientist — OpenAI solved a huge problem in computer science and didn't even notice
    url: https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/
  - name: Hacker News — 토론
    url: https://news.ycombinator.com/item?id=50767519
  - name: OpenAI Math — The matrix multiplication exponent is nine fourths (11월 24일 원고)
    url: https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026
    published: 2026-11-24T00:00:00+00:00
---

OpenAI가 11월 24일 낸 '행렬 곱셈 지수는 9/4' 원고에서, 외부 연구자들이 논문이 직접 말하지 않은 두 번째 결과를 찾아냈다고 뉴사이언티스트가 12월 5일 보도했어요. 불(Boolean) 회로의 크기에 대한 '초선형 하한'인데요. 텔아비브대 오르 자미르(Or Zamir)는 이 부분이 "행렬 곱셈 결과보다 더 크다"는 취지로 평가했어요.

**회로 하한이 뭐야?**

어떤 문제를 AND·OR 같은 논리 게이트로 풀 때 게이트가 최소 몇 개 필요한지를 따지는 거예요. 위쪽(이만큼이면 된다)은 알고리즘을 하나 만들면 보이지만, 아래쪽(이보다 적게는 절대 안 된다)은 가능한 모든 방법을 막아야 해서 훨씬 어려워요. 그래서 예전엔 겉보기에 쉬운 문제에서도 입력 크기에 정비례하는 '선형' 하한밖에 증명하지 못했어요. 이번에 나온 건 목록에 같은 값이 두 번 들어 있는지 가리는 '원소 구별' 문제에서, 필요한 게이트 수가 입력 크기 n보다 빠르게(n·(log n)^a 꼴) 늘어난다는 결과라고 해요.

**누가 어떻게 찾았어?**

OpenAI 원고는 행렬 곱셈 지수를 증명하는 과정에서 원소 구별 문제의 하한을 끌어다 썼는데, 외부 연구자들이 그 결과를 불 회로로 옮기는 단계까지 Lean(컴퓨터 증명 검사 언어)으로 확인했다고 해요. MIT 라이언 윌리엄스(Ryan Williams)는 이 분야가 1970년대 초부터 연구된 "블랙홀" 같은 영역이었다며, 아직 방법을 다 파악하진 못했지만 계산의 한계를 따지는 새 틀일 수 있다고 봤대요. 자미르는 다만 P≠NP 증명이 크게 가까워진 건 아니라고 선을 그었어요.

**어디까지 믿어도 돼?**

뉴사이언티스트는 OpenAI 내부에서 이 결과를 알아채지 못한 것 같다고 썼지만, 해커뉴스에선 OpenAI 연구자가 "이미 알고 있었다"고 답했다는 글이 공유됐어요. OpenAI는 잡지의 질의에 답하지 않았어요. AI가 쓴 원고가 길고 불친절해 하한이 정확히 어떻게 나왔는지는 연구자들도 아직 다 이해하지 못했고, 행렬 곱셈 결과를 포함한 외부 검토도 끝나지 않았어요. 다만 원문(뉴사이언티스트)은 열지 못했고 긱뉴스 요약과 해커뉴스 토론 기준이에요.
