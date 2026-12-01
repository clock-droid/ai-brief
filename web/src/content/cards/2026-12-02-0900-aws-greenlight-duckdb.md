---
title: "AWS '그린라이트', 회사 규칙을 수학 논리로 바꿔 에이전트 차단"
date: 2026-12-02T09:00:00+09:00
category: agents
sources:
  - name: "Techmeme — AWS launches Greenlight, an automated reasoning service that turns business rules into formal logic and blocks AI agents' actions that break them, in preview (Fast Company)"
    url: https://www.techmeme.com/261201/p47#a261201p47
    published: 2026-12-01T21:10:00+00:00
  - name: "Techmeme — AWS plans to move its analytics portfolio onto open-source database DuckDB, starting with Amazon Athena (The New Stack)"
    url: https://www.techmeme.com/261201/p52#a261201p52
    published: 2026-12-01T22:20:00+00:00
  - name: AWS — Automated Reasoning checks in Amazon Bedrock Guardrails (배경)
    url: https://aws.amazon.com/blogs/aws/minimize-ai-hallucinations-and-deliver-up-to-99-verification-accuracy-with-automated-reasoning-checks-now-available/
---

AWS가 리인벤트 기간인 12월 1일, 회사의 업무 규칙을 형식 논리로 옮겨 놓고 AI 에이전트가 그 규칙을 어기는 행동을 하려 하면 막는 서비스 '그린라이트(Greenlight)'를 미리보기로 내놨어요. 글로 적힌 업무 규칙을 수학적으로 검사할 수 있는 형태로 바꿔, 에이전트의 행동이 규칙에 맞는지 확률이 아니라 증명으로 판정하는 방식이에요.

이런 '자동 추론(automated reasoning)'은 AWS가 원래 클라우드 접근 권한 설정을 검증하던 기술인데요. 2024년부터 베드록 가드레일에 붙여 AI 답변이 정책 문서와 어긋나는지 검사하는 데 써 왔어요. 이번엔 답변이 아니라 에이전트의 '행동'을 실행 전에 거르는 쪽으로 넓힌 것. 같은 날 AWS는 석 달 전 덕DB(DuckDB) 개발사 덕랩스를 인수한 데 이어, 아마존 아테나(Athena)부터 분석 서비스들을 오픈소스 데이터베이스 덕DB 위로 옮기겠다고도 밝혔어요. 뉴스택은 AI 에이전트가 늘어나는 흐름에 건 베팅이라고 전했어요.

다만 원문(Fast Company·The New Stack)은 확인하지 못했고 Techmeme 헤드라인 기준이에요. 규칙을 논리로 옮기는 과정이 얼마나 정확한지는 아직 공개된 수치가 없어요.
