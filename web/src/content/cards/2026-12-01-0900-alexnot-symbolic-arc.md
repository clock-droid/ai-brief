---
title: "신경망 없는 AlexNot, ARC-AGI-2 13.3%…과제당 0.000035달러"
date: 2026-12-01T09:00:00+09:00
category: models
sources:
  - name: AlexNot 논문 (PDF)
    url: https://ncase.me/alexnot-paper/AlexNot2026.pdf
  - name: GitHub — ncase/alexnot
    url: https://github.com/ncase/alexnot
  - name: GeekNews
    url: https://news.hada.io/topic?id=38141
    published: 2026-11-30T18:33:35+00:00
---

신경망을 전혀 쓰지 않는 퍼즐 풀이 프로그램 'AlexNot'이 추상 추론 시험 ARC-AGI-2 공개 평가 세트에서 13.33%를 맞혔어요. 점수 자체보다 비용이 눈에 띄는데요. GPU 없이 과제당 CPU 30초, 추산 비용은 과제당 0.000035달러로, 2025년 상위 해법(과제당 약 0.2달러)보다 5,000배 이상 싸다고 해요. 코드는 저작권을 포기한 CC0로 공개됐어요.

ARC-AGI는 색칠된 격자 그림 몇 쌍을 보여 주고 그 규칙을 알아내 새 그림에 적용하게 하는 시험이에요. AlexNot은 언어모델 대신 핵심 지식(core knowledge) 개념으로 만든 작은 프로그래밍 언어 안에서 진화 탐색으로 규칙을 파이썬 프로그램으로 찾아요. 짧고 예시에 잘 맞는 프로그램일수록 높은 확률을 주는 방식이에요. ARC-AGI-1에서는 17.63%였고, 2025년 신경망 우승 해법 NVARC와 섞어 쓰자 캐글 순위표에서 31.53%가 나왔다고.

다만 공개 평가 세트 점수라 기존 해법의 비공개 평가 점수와 바로 견줄 수 없고, 논문도 신경망보다 낫다는 뜻은 아니라고 밝혔어요. 개념을 사람이 손으로 짜 넣어야 하는 기호 AI의 한계도 인정하며, 다음 방향으로 신경망과 섞는 방식을 제시했어요.
