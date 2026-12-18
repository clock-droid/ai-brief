---
title: "구글 \"제미나이, 49년 묵은 그래프 재구성 장벽 깼다\"…수학 성과 8건 정리"
date: 2026-12-19T06:00:00+09:00
category: science
sources:
  - name: Google Research — Mathematical proof discovery with Gemini
    url: https://research.google/blog/mathematical-proof-discovery-with-gemini/
    published: 2026-12-18T19:40:00+00:00
  - name: Google Research GitHub — Cogentic Research Papers (11월 공개분, 배경)
    url: https://github.com/google-research/google-research/tree/master/cogentic_research_papers
    published: 2026-11-25T00:00:00+00:00
---

구글 리서치가 12월 18일, 제미나이(Gemini) 기반 다중 에이전트 수학 시스템 '코젠틱(Cogentic)'으로 최근 몇 달 동안 얻은 결과 8건을 공식 블로그에 한데 모아 발표했어요. 11월 깃허브에 올렸던 소인수분해·내시 균형 논문에 더해, 수론의 코언-렌스트라(Cohen–Lenstra) 추측과 에르되시-하이날(Erdős–Hajnal) 추측처럼 이전에 소개하지 않았던 결과가 새로 들어 있어요.

**새로 나온 결과는 뭐야?**

가장 오래된 문제는 수론이에요. 정수의 소인수분해가 '유일하지 않게' 되는 큰 수 체계에서 그 어긋남을 재는 '류군(class group)'의 평균 행동을 1984년 코언과 렌스트라가 예측했는데, 대부분 증명되지 않았어요. 구글은 수론학자 카를로 파가노(Carlo Pagano)와 함께 5-꼬임(5-torsion)이라는 평균값을 정확히 2로 못 박아, 1971년 이후 처음으로 새 '정확한' 경우를 증명했다고 밝혔어요.

그래프 쪽에선 1964년 하라리(Harary)가 낸 '간선 재구성 추측'이 눈에 띄어요. 연결선을 하나씩 지운 그래프 묶음만 보고 원래 그래프를 되살릴 수 있느냐는 문제인데요. 1977년 뮐러(Müller)의 결과 이후 간선이 n log n개 이상인 그래프에서만 보장됐던 것을, 간선이 1000n개처럼 꼭짓점 수에 비례하는 수준이어도 된다고 끌어내렸다고 해요. 49년 묵은 밀도 장벽이라는 것. 에르되시-하이날 추측은 경로 P5까지만 풀려 있었는데, 제미나이가 P6을 먼저 증명했고(정준혁·이준경 교수 검증) 모든 경로로 넓히던 중 퉁 응우옌(Tung H. Nguyen)이 이미 일반 경우를 증명한 걸 알게 됐다고 구글은 적었어요.

**어디까지 믿어도 돼?**

게임 이론의 '가상 플레이(fictitious play)' 수렴 속도 결과는 다른 연구진이 동시에 비슷한 결과를 냈다고 블로그가 직접 밝혔어요. 소인수분해 L[1/3] 결과도 실제 쓰이는 방법보다 훨씬 느린 이론적 결과라고 구글 스스로 덧붙였고요. 블로그는 성과 목록이라 각 결과의 동료 심사 여부는 하나하나 적지 않았어요.
