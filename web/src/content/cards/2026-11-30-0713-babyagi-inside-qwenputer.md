---
title: "모델 가중치 안에 CPU, 이번엔 에이전트 루프까지"
date: 2026-11-30T07:13:00+09:00
category: agents
sources:
  - name: 유튜브 — Latent Space (요헤이 나카지마 출연)
    url: https://www.youtube.com/watch?v=FE8To1gW1Jw
    published: 2026-11-29T20:20:59+00:00
  - name: Hardware Busters — Qwenputer compiles a RISC-V CPU into an LLM's weights
    url: https://hwbusters.com/news/qwenputer-compiles-a-risc-v-cpu-into-an-llms-weights-and-it-just-drew-a-frame-of-doom/
    published: 2026-11-02T00:00:00+00:00
  - name: GitHub — divagr18/qwenputer
    url: https://github.com/divagr18/qwenputer
---

에이전트 프레임워크 BabyAGI를 만든 요헤이 나카지마(Yohei Nakajima)가 언어모델 가중치 안에 '할 일 목록을 돌리는 에이전트 루프'를 집어넣는 실험을 했다고 AI 팟캐스트 레이턴트 스페이스(Latent Space)가 11월 29일 공개한 영상에서 소개했어요. 'BabyAGI Inside'라는 시연에서 큐원(Qwen) 모델이 할 일 목록을 쓰고 (2 + 3) × 4를 한 단계씩 풀어 나가는데요. 목록을 다음 단계로 넘기고 정해진 횟수가 되면 실행을 멈추는 제어기는 프로그램이 아니라 모델 안에 컴파일돼 들어가 있다고 해요.

**가중치 안에 CPU를 넣는다는 게 뭐야?**

이 흐름의 출발점은 11월 초 공개된 '큐원퓨터(Qwenputer)'예요. 디비얀시 아그라왈(Divyansh Agrawal)이 알리바바의 Qwen3.5-4B 앞에 트랜스포머 층 11개를 붙여 32비트 RISC-V CPU를 만들었는데, 이 층들의 값은 학습한 게 아니라 컴파일러가 계산해 넣은 것이에요. 보통 모델은 계산을 '그럴듯하게 추측'하지만, 이건 모델 안에 진짜 계산기를 심은 셈이에요. 큰 수 곱셈 시험에서 원래 모델은 100점 만점에 55점이었는데 큐원퓨터는 97.5점으로, 파이썬을 불러 쓰는 원래 모델과 같은 수준이었다고 Hardware Busters가 전했어요. 비샬 바라이야(Vixhal Baraiya)는 가중치 안에 파일 시스템을 만들었고, 나카지마는 이 둘을 보고 에이전트 루프까지 넣어 본 것.

다만 영상 자막은 확인하지 못했고 영상 설명·큐원퓨터 보도 기준이에요. 큐원퓨터도 실용 계산 장치는 아니에요. 게임 둠(Doom) 한 장면을 그리는 데 처음엔 50분 넘게 걸렸고, 개발자 스스로 "게임 플레이가 아니라 한 장면"이라고 했어요.
