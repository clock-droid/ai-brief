---
title: "앤트로픽 '플래시프루브' 30배 빨라져…\"약속한 모델 돌리는지 증명\""
date: 2026-12-19T06:00:00+09:00
category: safety
sources:
  - name: "Anthropic — Progress on FlashProve: New features and improved efficiency"
    url: https://www.anthropic.com/research/progress-on-flashprove
    published: 2026-12-17T00:00:00+00:00
  - name: X (@AnthropicAI)
    url: https://x.com/AnthropicAI/status/2133985631860846733
tweet:
  author: Anthropic
  handle: AnthropicAI
  text: "We’ve updated FlashProve, our prototype for provable inference—a tool to help verify that a model provider is running the model it says it is. It’s up to 30x more efficient, can prove that safeguards were applied, and can keep model architecture private. https://t.co/NZBU1R08mY"
  url: https://x.com/AnthropicAI/status/2133985631860846733
---

앤트로픽이 AI 서비스가 정말 약속한 모델로 답했는지를 암호학적으로 증명하는 연구 도구 '플래시프루브(FlashProve)'를 고쳐 내놨어요. 11월 첫 공개 때보다 증명 속도가 최대 30배 빨라졌고, 모델 구조를 숨기거나 안전장치가 실제로 돌았다는 것까지 증명할 수 있게 됐다고 해요.

**이게 왜 필요해?**

API로 AI를 쓰는 사람은 서버 안에서 무슨 모델이 돌았는지 볼 수 없어요. 해킹된 서버가 답을 바꿔치기하거나 더 싼 모델로 몰래 바꿔도 알기 어려운 것. 플래시프루브는 회사가 모델 가중치를 미리 '봉인(commit)'해 두고, 답마다 그 모델과 일치한다는 짧은 증명을 붙이게 해요. 가중치는 드러내지 않는 '영지식 증명(zero-knowledge proof)'이라서 영업 비밀은 지킬 수 있어요. 앤트로픽은 이런 증명이 AI 개발 속도를 검증하는 데도 쓰일 수 있다고 봤어요.

**이번엔 뭐가 달라졌어?**

증명 처리량이 H100 한 장에서 초당 110토큰에서 최대 3,680토큰으로 늘었어요. 비용은 같은 작업을 일반 추론 엔진(vLLM)으로 처리할 때의 3~5배로 추정했고, 확인은 CPU 코어 하나에서 0.3~0.6초면 된다고. 처리할 수 있는 길이도 약 1,000토큰에서 최대 25만 6,000토큰으로 늘었어요. 구조 숨기기는 라마 4 매버릭(Llama 4 Maverick)과 엔비디아 네모트론 3 슈퍼(Nemotron 3 Super)처럼 전혀 다른 두 모델 중 어느 걸 썼는지 감추는 시연으로 보였어요.

다만 여전히 연구 시제품이고 독립 보안 감사를 받지 않았다고 앤트로픽이 밝혔어요. 16비트 부동소수점 증명도 자체 반올림 규칙을 쓴 개념 증명이라 GPU 계산과 작은 차이가 남아요.
