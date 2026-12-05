---
title: "세미애널리시스 \"에이전트 추론의 다음 병목은 KV 캐시 스와핑\""
date: 2026-12-06T00:00:00+09:00
category: infra
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2128943300899987765
    published: 2026-12-04T20:03:31+00:00
  - name: X (@SemiAnalysis_) — 2/3
    url: https://x.com/SemiAnalysis_/status/2128943303169057221
    published: 2026-12-04T20:03:31+00:00
  - name: X (@SemiAnalysis_) — 3/3
    url: https://x.com/SemiAnalysis_/status/2128943304108601726
    published: 2026-12-04T20:03:32+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "Decode chips keep getting faster. So, what slows them down next? We think KV cache swapping becomes the metric that matters most for agentic inference. Agents work in turns, and while one waits on a tool, its cache often leaves the chip. Every turn has to bring it back. (1/3)🧵 https://t.co/iwm6l5eQN2"
  url: https://x.com/SemiAnalysis_/status/2128943300899987765
---

반도체 분석 회사 세미애널리시스(SemiAnalysis)가 12월 4일, AI 에이전트를 돌리는 추론에서 앞으로 가장 중요한 지표는 'KV 캐시 스와핑'이 될 거라고 주장했어요. 칩이 답을 뽑아내는 속도는 계속 빨라지는데, 이제는 칩 밖으로 나갔던 기억을 다시 불러오는 시간이 발목을 잡는다는 것.

KV 캐시는 모델이 앞서 읽은 대화 내용을 계산해 담아 두는 메모리예요. 에이전트는 한 번 답하고 끝나는 게 아니라 도구를 부르고 결과를 기다리는 식으로 여러 차례 주고받는데요. 기다리는 동안 그 캐시가 칩 밖으로 밀려나는 일이 잦아서, 차례가 돌아올 때마다 다시 들여와야 해요. 세미애널리시스는 예전 고대역폭 메모리(HBM) GPU에선 이 느린 불러오기가 대기열 뒤에 숨었지만, 답을 빨리 뽑는 칩일수록 대기열이 짧아져 불러오기 자체가 기다림이 된다고 설명했어요. 그래서 가장 빠른 추론 랙은 칩 옆에 D램을 두는데, 엔비디아 LPX가 SRAM 128GB에 DDR5 12TB를 짝지은 게 예라고 했어요.

저장 위치도 나눴어요. 한동안 쉬는 긴 문맥은 SSD에, 지금 돌아가는 에이전트 세션은 DDR5에 두는 게 맞다고 봤는데요. DDR5-6400 메모리 하나가 초당 51.2GB를 옮겨, PCIe 5세대 SSD(초당 14.0GB)의 3.7배라는 것. "DDR5는 책상 서랍, SSD는 복도 끝 서류함"이라는 비유를 들었어요. 다만 이 스레드는 세미애널리시스가 파는 메모리 시장 모델을 소개하며 끝나는 분석가 전망이고, 실제 에이전트 작업에서 스와핑 시간이 얼마인지 측정치는 내놓지 않았어요.
