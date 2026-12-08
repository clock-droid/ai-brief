---
title: "앤트로픽 \"에이전트 만들기 전, 그냥 코드로 될지부터 따져라\""
date: 2026-12-09T00:00:00+09:00
category: agents
sources:
  - name: Claude (앤트로픽) — How Anthropic's engineers turn ideas into AI agents
    url: https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents
    published: 2026-12-08T00:00:00+00:00
  - name: The Decoder — Anthropic tells companies to check whether simple code will do before building an AI agent
    url: https://the-decoder.com/anthropic-tells-companies-to-check-whether-simple-code-will-do-before-building-an-ai-agent/
    published: 2026-12-08T13:11:17+00:00
---

앤트로픽(Anthropic)이 고객사에 파견하는 엔지니어(FDE)들이 쓰는 'AI 에이전트를 실제 업무에 올리는 절차'를 공개했어요. 핵심 메시지는 의외로 소박해요. 기업 팀은 이제 며칠이면 에이전트 시제품을 만들지만, 운영에 올리기까지는 훨씬 오래 걸리고, 그 시간 대부분은 에이전트 자체가 아니라 주변 일(시스템 접근 권한, 보안 심사, 현업 전문가 검토, 책임자 승인)에 들어간다는 것.

절차는 5단계 13걸음이에요. 쓸 일을 고르고, 지금 일하는 방식을 조사해 설계하고, 만들고 평가한 뒤 실제 운영 옆에서 '그림자 모드'로 돌려 보고, 증거로 출시를 결정하고, 출시 뒤엔 사람 검토를 줄여 가며 계속 측정할 책임자를 둔다는 순서예요. 첫 관문에서 앤트로픽은 "에이전트가 맞는 일인가"부터 묻는다고 했어요. 예측은 기존 머신러닝 모델이, 최적화는 OR 솔버가, 완전히 정해진 흐름은 평범한 코드가, 한 번의 분류·요약은 API 호출 한 번이 나을 수 있다는 것. 규칙을 적어 보면 완전히 결정적인 일에 에이전트를 만드는 게 흔한 실패라고 짚었어요.

준비 점검에서 일정 위험의 대부분이 나온다며 접근 요청·테스트 환경·보안 심사를 첫날부터 시작하라고 권했어요. 평가는 손으로 고른 과거 사례보다 실제 운영 데이터 스냅숏으로 만들라는 조언도 붙였어요. 다만 고객 사례에서 나온 회사의 실무 지침이고, 이 절차로 성공률이 얼마나 오르는지 같은 수치는 없어요.
