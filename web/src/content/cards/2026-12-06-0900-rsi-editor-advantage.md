---
title: "자기개선 에이전트, 점수는 올라도 '고치는 실력'은 제자리"
date: 2026-12-06T09:00:00+09:00
category: agents
post: 2026-12-06-0900-rsi-editor-advantage-summary
tweet:
  author: Anja Surina
  handle: AnjaSurina
  text: "1/ Self-modifying agents get better at benchmark tasks. Do they also get better at improving themselves? We propose a way to measure the mechanism behind recursive self-improvement directly 🔁.\n\nNew paper: \"Waiting for Gödel: Do Self-Improving Agents Improve at Improving?\" 🧵"
  url: https://x.com/AnjaSurina/status/2128872532161814638
sources:
  - name: "arXiv — Waiting for Gödel — Do Self-Improving Agents Improve at Improving? (Surina·Foster·Kirsch·Hughes)"
    url: https://arxiv.org/abs/2612.06167
    published: 2026-12-03T17:55:15+00:00
  - name: X (@AnjaSurina)
    url: https://x.com/AnjaSurina/status/2128872532161814638
    published: 2026-12-04T15:22:18+00:00
  - name: X (@inherent_labs) — Inherent Laboratories
    url: https://x.com/inherent_labs/status/2128873435858387262
  - name: Meta AI — Hyperagents (배경)
    url: https://ai.meta.com/research/publications/hyperagents
---

AI 에이전트가 자기 코드를 고치면 시험 점수는 올라가지만, '고치는 실력' 자체가 나아진다는 증거는 약하다는 논문이 나왔어요. 인허런트 연구소(Inherent Laboratories)와 스위스 로잔공대(EPFL)의 아냐 수리나(Anja Surina) 등 4명이 12월 3일 arXiv에 올리고 4일 X에 알렸어요. 재귀적 자기개선(RSI)이 실제로 일어나는지 재는 방법을 새로 제안한 연구예요.

**재귀적 자기개선이 뭐야?**

시스템이 스스로를 고친 결과, 다음번 고치는 일도 더 잘하게 되는 되먹임 고리예요. 공부를 잘하게 되는 것과 '공부하는 법'을 잘하게 되는 것의 차이와 비슷해요. 그동안은 벤치마크 점수가 점점 빨리 오르는지를 보고 이 고리를 짐작했는데요. 연구진은 점수 상승이 '고치는 능력이 좋아졌다'와 '고칠 거리가 많은 상태였다'를 구분하지 못한다고 봤어요.

**어떻게 쟀어?**

고치는 쪽(편집자)과 고쳐지는 쪽(대상)을 나눴어요. 같은 대상을 처음 에이전트와 스스로 진화한 에이전트에게 각각 고치게 하고, 결과 점수 차이를 '편집자 우위(editor advantage)'로 잰 것. 모델 가중치는 그대로 두고 프롬프트·도구·제어 흐름을 담은 실행 틀(하네스)만 고치게 했어요. 키미 K3·K3.1 프로, GLM-5.3 플래시, 클로드 소넷 5.5·오퍼스 5.5 등 5개 모델을 폴리글롯·터미널벤치 2.0·ARC-AGI-3 세 벤치마크에서 시험했어요.

결과는 엇갈렸어요. 모든 모델에서 자기 수정 뒤 검증 점수는 올랐지만, 진화한 편집자가 처음 편집자보다 더 나은 수정을 꾸준히 내지는 못했어요. 편집자 우위는 대부분 플러스였지만 0과 뚜렷이 구분되지 않는 경우가 많았다고. 대신 수정 한 번에 쓰는 토큰은 대체로 줄었는데, 연구진은 이걸 수정의 질이 아니라 효율이 좋아진 것으로 읽었어요.

**어디까지 믿어도 돼?**

연구진은 메타의 '하이퍼에이전트(Hyperagents)' 연구가 보고한 큰 자기개선 효과도 다시 따져 봤어요. 처음 편집자에게 "이전 에이전트와 평가 결과가 어디 저장돼 있는지" 한 문장만 알려 줘도 그 격차가 크게 줄었다는 것. 다만 하네스만 고친 실험이고, 비교마다 대상이 3개뿐이며, 클로드 모델은 고치는 역할로만 썼다는 한계를 연구진 스스로 적었어요. 작은 우위가 더 넓은 자기 수정에서도 그렇다는 뜻은 아니라는 것.
