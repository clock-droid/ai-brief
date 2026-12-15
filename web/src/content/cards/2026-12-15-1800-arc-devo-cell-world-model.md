---
title: "아크 연구소 '데보', 세포 발달 18단계 앞까지 시뮬레이션"
date: 2026-12-15T18:00:00+09:00
category: science
sources:
  - name: "Arc Institute — Devo, A Spatiotemporal World Model of Cell-State Transitions"
    url: https://arcinstitute.org/news/devo
    published: 2026-12-14T23:09:00+00:00
  - name: X (@arcinstitute)
    url: https://x.com/arcinstitute/status/2132614053692629004
    published: 2026-12-14T23:09:00+00:00
  - name: "Arc Institute — first virtual cell model State (배경)"
    url: https://arcinstitute.org/news/virtual-cell-model-state
tweet:
  author: Arc Institute
  handle: arcinstitute
  text: "Single-cell sequencing destroys the cell it measures, leaving models to guess the path between states. @zhou_jingtian, @StephenQuake, @james_y_zou and team built Devo: a spatiotemporal world model that simulates continuous cell trajectories without drifting of…"
  url: https://x.com/arcinstitute/status/2132614053692629004
---

아크 연구소(Arc Institute)가 14일, 세포가 발달 단계를 거치며 어떻게 바뀌어 가는지 이어서 시뮬레이션하는 AI '데보(Devo)'를 프리프린트로 공개했어요. 한 번에 한 단계만 예측하던 기존 모델과 달리, 최대 18단계를 연달아 굴려도 실제 세포에서 크게 벗어나지 않았다는 게 핵심이에요.

**왜 어려운 문제였어?**

세포 하나의 유전자 발현을 읽는 단일세포 시퀀싱은 측정하는 순간 세포를 파괴해요. 같은 세포를 시간에 따라 계속 볼 수 없으니, 모델은 서로 다른 시점의 '스냅숏' 사이를 추측으로 이어야 했던 것. 아크가 앞서 낸 가상 세포 모델 '스테이트(STATE)'는 약물·유전자 조작 뒤 세포가 한 번 어떻게 반응하는지를 예측했어요. 하지만 한 단계 예측을 여러 번 이어 붙이면 오차가 쌓여 금세 엉뚱한 세포가 돼요.

**이번엔 뭐가 달라졌어?**

데보는 세포와 그 주변 세포, 세포 종류, 신호 조건을 함께 보고 앞으로의 경로를 예측하는 '세계 모델(world model)'이에요. 제브라피시·생쥐·사람 배아 세포 약 176만 개로 시험했을 때 한 단계 예측은 스테이트와 비슷했고, 18단계까지 이어 가도 정확도를 지켰다고 해요. 제브라피시 유전자 결손 효과, 뇌종양(교모세포종) 진행, 생쥐 뇌 노화의 부위별 차이도 재현했고, 학습에 쓰지 않은 환자의 폐암 병변 진행도 예측했다고 밝혔어요. 연구진은 여러 단계의 세포 조작을 실험실에 들어가기 전에 컴퓨터로 먼저 물어보는 것을 목표로 꼽았어요.

**어디까지 믿어도 돼?**

동료 심사 전 프리프린트이고, 결과는 공개 데이터 위의 시뮬레이션이에요. 아크 스스로 큰 줄기의 분화 경로에 강하고, 아주 가까운 자매 세포 운명은 아직 잘 가르지 못하며, 전체 유전자가 아닌 일부만 쓴다고 한계를 밝혔어요.
