---
title: "AWS '그린라이트', 회사 규칙을 수학 논리로 바꿔 에이전트 차단"
date: 2026-12-02T09:00:00+09:00
category: agents
sources:
  - name: "About Amazon — AWS Greenlight lets organizations trust AI with complex work"
    url: https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
    published: 2026-12-01T16:30:32+00:00
  - name: "GeekWire — With 'Greenlight,' AWS is using math to keep AI agents from going rogue"
    url: https://www.geekwire.com/2026/with-greenlight-aws-is-using-math-to-keep-ai-agents-from-going-rogue/
    published: 2026-12-01T17:06:43+00:00
  - name: "Techmeme — AWS launches Greenlight, an automated reasoning service that turns business rules into formal logic and blocks AI agents' actions that break them, in preview (Fast Company)"
    url: https://www.techmeme.com/261201/p47#a261201p47
    published: 2026-12-01T21:10:00+00:00
  - name: "About Amazon — Amazon Athena on DuckDB: faster, cheaper queries for the agentic era"
    url: https://www.aboutamazon.com/news/aws/amazon-athena-duckdb-faster-analytics-queries
    published: 2026-12-01T16:30:10+00:00
  - name: "GeekWire — Amazon's DuckDB bet takes shape as AWS rebuilds Athena data service around the popular database"
    url: https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/
    published: 2026-12-01T16:45:05+00:00
  - name: "Techmeme — AWS plans to move its analytics portfolio onto open-source database DuckDB, starting with Amazon Athena (The New Stack)"
    url: https://www.techmeme.com/261201/p52#a261201p52
    published: 2026-12-01T22:20:00+00:00
  - name: AWS — Automated Reasoning checks in Amazon Bedrock Guardrails (배경)
    url: https://aws.amazon.com/blogs/aws/minimize-ai-hallucinations-and-deliver-up-to-99-verification-accuracy-with-automated-reasoning-checks-now-available/
---

AWS가 라스베이거스 리인벤트(re:Invent) 기간인 12월 1일, 회사의 업무 규칙을 수학적 형태로 옮겨 놓고 AI 에이전트가 그 규칙을 어기는 행동을 하려 하면 막는 서비스 '그린라이트(Greenlight)'를 미리보기로 내놨어요. 에이전트의 행동이 규칙에 맞는지를 확률이 아니라 논리적 증명으로 판정하겠다는 것.

**어떻게 막는 거야?**

그린라이트는 회사의 업무 자료·절차·보안 기준·운영 매뉴얼과 에이전트가 쓰는 도구, 과거 실행 기록을 읽고 규칙 초안을 만들어요. 긱와이어(GeekWire)에 따르면 규칙끼리 충돌하는지 검사한 뒤 사람이 승인하는 구조예요. 승인된 규칙은 수학적 표현으로 바뀌어, AWS가 10월 공개한 오픈소스 에이전트 샌드박스 '스트랜즈 박스(Strands Box)'에서 집행돼요. 규칙은 에이전트 바깥에 있어 에이전트가 보거나 고칠 수 없고, 모든 행동을 규칙과 대조해 어기는 행동은 막아요. 클로드 코드(Claude Code)·코덱스(Codex)·키로(Kiro)에서 쓸 수 있고, 델타항공·세일즈포스·서비스나우·액센추어가 도입을 검토 중이라고 AWS는 밝혔어요.

이런 '자동 추론(automated reasoning)'은 AWS가 10년 동안 클라우드 보안 점검에 써 온 기술인데요. 누가 어떤 자원에 접근할 수 있는지, S3 버킷이 인터넷에 열려 있는지를 따지는 데 썼고, 2024년부터는 베드록 가드레일에서 AI 답변이 정책 문서와 어긋나는지 검사하는 데도 써 왔어요. 이번엔 답변이 아니라 에이전트의 '행동'을 실행 전에 거르는 것. AWS의 마빈 타이머(Marvin Theimer) 부사장은 기존 가드레일을 두고 "100번 중 99번은 돌아가지만, 규모가 커지면 그걸로는 부족하다"고 말했어요.

**같은 날 나온 덕DB 소식은?**

AWS는 석 달 전 인수하기로 한 덕DB(DuckDB) 개발사 덕랩스(DuckLabs)와 함께 분석 서비스 아테나(Athena)를 덕DB 위에 다시 올린 미리보기도 내놨어요. 기존 아테나보다 최대 2배 빠르고, 100GB 이상 조회는 비용이 최대 절반으로 준다고 AWS는 밝혔어요. EMR이 다음 차례이고, 레드시프트(Redshift)에도 덕DB가 들어가요. 에이전트는 한꺼번에 많은 조회를 보내고 빠른 답을 원하는 만큼, 한 서버에서 대부분의 조회를 처리하는 덕DB가 맞는다는 게 AWS의 설명이에요.

**어디까지 믿어도 돼?**

증명이 보장하는 건 회사가 적어 넣은 규칙까지예요. 타이머도 그 규칙이 회사가 의도한 모든 것을 담지 못할 수 있다고 인정했어요. 발표문과 긱와이어 모두 가격은 밝히지 않았어요. 다만 원문(Fast Company·The New Stack)은 열리지 않아(접근 차단) 아마존 발표문과 긱와이어 보도 기준이에요.
