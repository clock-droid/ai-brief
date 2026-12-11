---
title: "딥마인드 AI, 송전망 병목 풀 설정을 밀리초 만에 찾는다"
date: 2026-12-12T03:00:00+09:00
category: future
sources:
  - name: Google DeepMind — Easing power grid congestion
    url: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/
    published: 2026-12-11T14:59:34+00:00
  - name: X (@GoogleDeepMind)
    url: https://x.com/GoogleDeepMind/status/2131403865073274908
tweet:
  author: Google DeepMind
  handle: GoogleDeepMind
  text: "Meet CANOS-PST and CANOS-Switch: two physics-grounded AI models built to ease power grid congestion in milliseconds. They use hardware the grid already has to reroute electricity around bottlenecks faster than conventional tools. Find out more → https://t.co/dpbNrc9yXK pic.twitter.com/qOXSZNzw3o"
  url: https://x.com/GoogleDeepMind/status/2131403865073274908
---

구글 딥마인드(Google DeepMind)가 12월 11일, 송전망의 병목을 비싼 발전량 조정 없이 풀어 줄 설정을 밀리초 단위로 찾는 AI 모델 두 개(CANOS-PST, CANOS-Switch)를 공개했어요. 실제 망을 본뜬 시뮬레이션에서 기존 최적화 도구만큼 과부하를 줄이면서 100~1,000배 빨랐다고 해요.

**송전망 혼잡이 뭐야?**

전기가 충분히 있어도 그 전기를 필요한 곳까지 보낼 송전선 용량이 모자라는 상황이에요. 선마다 실어 나를 수 있는 양에 한계가 있고, 넘으면 선이 과열되는데요. 선 하나만 과부하가 걸려도 전체 망이 위험해지니, 운영자는 병목 한쪽 발전소 출력을 줄이고 다른 쪽을 늘리는 식으로 막아 왔어요. 딥마인드는 이 비용이 2025년 미국에서 170억 달러를 넘었고, 유럽은 2024년 약 89억 유로였다며 상당 부분이 소비자 요금으로 넘어간다고 적었어요.

**이번엔 뭐가 달라졌어?**

예전에도 발전량을 건드리지 않고 전기 길을 바꾸는 방법은 있었어요. 선마다 흐르는 양을 조절하는 위상조정변압기(PST)와, 변전소 안 연결을 끊고 잇는 스위치예요. 문제는 하나만 바꿔도 망 전체로 영향이 퍼져서 전통적인 최적화 도구로 계산하면 너무 느렸다는 것. 그래서 쓸 수 있는 설비가 있어도 비싼 발전량 조정으로 돌아가곤 했어요.

두 모델은 망의 현재 모습(구조, 지점별 수요·발전)을 받아 그래프 신경망과 미분 가능한 전력 흐름 계산기를 함께 써서 물리적으로 유효한 설정을 내놓아요. 변전소 1,000곳 넘는 합성 망에서 CANOS-PST는 PST 29개로 선 과부하를 31% 줄여 기존 최적화 도구와 같은 성과를 냈고, CANOS-Switch는 스위치 15개로 과부하를 21% 줄였다고 해요. 빠른 근사 계산기(10%)의 두 배, 느리고 정확한 최적화 도구(20%)와 비슷한 수준이에요.

**AI·경제와는 어떻게 이어져?**

AI 데이터센터가 늘면서 전력망 여유가 업계의 병목이 되고 있는데요. 딥마인드는 이 속도라면 운영자가 매일 생기는 병목을 발전량 조정 없이 풀 수 있고, 장기적으로는 혼잡 때문에 탈락할 뻔한 태양광·풍력 발전소 신청도 받아들일 여지가 생긴다고 봤어요.

다만 결과는 모두 시뮬레이션이에요. 딥마인드 스스로도 실제 관제실에선 여러 설비를 함께 조정해야 하고, 쓰이려면 전문가의 엄격한 오프라인 시험과 실제 운영 비교를 거쳐야 한다고 밝혔어요.
