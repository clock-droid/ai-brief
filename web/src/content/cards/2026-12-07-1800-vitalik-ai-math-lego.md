---
title: "부테린 \"AI는 레고 1천 개를 쥔다, 그래서 은하급\""
date: 2026-12-07T18:00:00+09:00
category: science
post: 2026-12-07-1800-vitalik-ai-math-lego-summary
sources:
  - name: "Vitalik Buterin — What AI math is like"
    url: https://vitalik.eth.limo/general/2026/12/07/what_ai_math_is_like_a_look_into_the_sub-n-log-n_multiplication_algorithm.html
    published: 2026-12-07T00:00:00+00:00
  - name: X (@vitalikbuterin)
    url: https://x.com/vitalikbuterin/status/2129805681176051802
    published: 2026-12-07T05:10:18+00:00
tweet:
  author: vitalik.eth
  handle: vitalikbuterin
  text: "What AI math is like: a look into the sub-n-log-n multiplication algorithm https://t.co/Ce14FX3zVA The goal of this was not to study multiplication. Rather, it's a look into what \"superhuman AI math\" actually looks like on the inside. My verdict: it's the same sort of…"
  url: https://x.com/vitalikbuterin/status/2129805681176051802
---

이더리움 창시자 비탈릭 부테린(Vitalik Buterin)이 AI가 찾은 'n log n보다 빠른 곱셈 알고리즘'을 직접 뜯어본 뒤, 초인 AI 수학도 결국 사람 수학과 같은 블록 조립이라고 판정했어요. 차이는 손아귀 크기예요. 사람은 한 번에 5~9개를 머릿속에 쥐지만 AI는 1천 개를 쥔다는 것.

**왜 대부분 '은하급'이야?**

최근 AI의 알고리즘 발견은 대부분 입력이 커질 때의 계산량 비율은 뛰어나지만, 앞에 붙는 상수가 너무 커 현실적인 크기에선 쓸모가 없어요. 이런 걸 '은하급(galactic)'이라고 불러요. 부테린은 곱셈 알고리즘이 고전적인 고속 푸리에 변환(FFT) 틀 위에 여러 기법을 겹겹이 얹은 구조라는 걸 보여 주며, 사람 손이 닿지 않았던 이유인 '많은 부품'이 바로 상수를 키운 원인이라고 설명했어요.

**암호에는 무슨 뜻이야?**

그래서 그는 AI가 더 영리해져도 복잡도가 커질수록 이득은 줄어, 암호 대부분은 '부서지기'보다 키 길이를 늘려야 하는 '다친' 상태로 자리 잡을 것이라고 예상했어요. 예외로 소문난 타원곡선 공격은 지수적 문제라 실전적 위협일 가능성이 꽤 높다고 짚었어요. 소인수분해가 이차 체에서 수체 체로 넘어오며 실제로 약해진 것과 같은 길이라는 것.

다만 그 타원곡선 공격은 아직 공개되지 않은 소문이고, 이 판정은 알고리즘 하나를 들여다본 한 사람의 해석이에요.
