---
title: "아르시, 426B 루프 모델 'Neo-Flash' 공개…19일 학습"
date: 2027-01-02T09:00:00+09:00
category: models
post: 2026-12-26-1500-grok-looped-models-roundup
sources:
  - name: Arcee AI — Introducing Neo-Flash-Base and Neo-Lite-Base
    url: https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base
    published: 2027-01-01
  - name: Techmeme — Arcee releases open-weight base models Neo-Flash and Neo-Lite
    url: https://www.techmeme.com/270101/p13#a270101p13
    published: 2027-01-01T20:45:45+00:00
  - name: Hugging Face — arcee-ai/Neo-Flash-Base
    url: https://huggingface.co/arcee-ai/Neo-Flash-Base
  - name: Hugging Face — arcee-ai/Neo-Lite-Base
    url: https://huggingface.co/arcee-ai/Neo-Lite-Base
figure:
  src: https://arcee-vids.b-cdn.net/03-code-benchmark.gif
  alt: "가로축은 학습 연산량(FLOPs), 세로축은 코드 벤치마크 점수인 산점도. Neo-Flash-Base가 약 58점으로 연산량 10의 24제곱 근처에 있고, 그보다 연산을 훨씬 많이 쓴 딥시크 V4 프로·라마 3.1 405B보다 높으며, 네모트론 3 울트라만 약간 더 높음"
  caption: "공개 베이스 모델들의 학습 연산량과 코드 점수. Neo-Flash-Base는 비슷한 연산을 쓴 모델 중 가장 높고, 수 배 많은 연산을 쓴 네모트론 3 울트라에 조금 못 미침"
  credit: Arcee AI
  url: https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base
  width: 2304
  height: 1379
---

미국 AI 회사 아르시(Arcee AI)가 1월 1일 오픈 가중치 베이스 모델 두 개를 허깅페이스에 올렸어요. 주력인 Neo-Flash-Base는 매개변수 4,260억 개(426B)짜리로, 가운데 층을 여러 번 다시 도는 '루프(looped)' 구조를 썼고 GPU 2,016개로 약 19일 만에 학습했다고 밝혔어요.

**베이스 모델이 뭐야?**

대화용으로 다듬기 전, 대량의 글과 코드로 다음 낱말 맞히기만 학습한 상태의 모델이에요. 바로 챗봇으로 쓰기보다는 다른 회사나 연구자가 자기 용도에 맞게 추가 학습하는 출발점이 되는 것. 아르시는 이번 두 모델을 2세대의 첫 사전학습 결과라고 소개했어요.

**무엇이 새로워?**

Neo-Flash는 전문가 혼합(MoE) 구조예요. 576개의 '전문가' 묶음 중 낱말마다 4개만 골라 써서, 전체 426B 가운데 한 번 지날 때 실제로 움직이는 매개변수는 70억 4천만 개예요. 여기에 48층 중 가운데 24층을 세 번 돌게 해 실질 깊이를 96층으로 늘렸어요. 같은 책을 여러 번 읽게 하는 셈인 것. 루프는 학습이 70%쯤 진행된 뒤에 켰고, 다섯 가지 크기에서 루프를 넣으면 69개 과제 종합 점수가 2.0~4.7점 올랐다고 해요. 큰 모델일수록 추론·수학에서 이득이 컸다고.

효율 주장도 커요. 아르시는 같은 코드 손실에 이르는 데 전작 트리니티 라지(Trinity Large)보다 학습 연산이 156분의 1이면 된다고 추정했고, 실제 Neo-Flash는 트리니티 라지보다 연산을 약 24% 덜 쓰고 코드 평가에서 5.16점 높았다고 했어요. 함께 낸 Neo-Lite-Base(206B)는 65조 토큰으로 학습했는데, 아르시는 오픈 가중치 모델 중 공개된 가장 큰 학습량이라고 봤어요.

**어디까지 믿어도 돼?**

점수는 모두 아르시의 자체 측정이고, 대화용 모델이 아니라 베이스 모델끼리 견준 거예요. 발표문에는 라이선스가 적혀 있지 않았어요. 학습 인프라 사정도 솔직하게 밝혔는데요. 하루 평균 7번 학습이 끊겼고(과열·메모리 오류·네트워크 손상), 274번 중 252번은 자체 에이전트가 사람 손 없이 복구했다고 해요.
