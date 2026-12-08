---
title: "코덱스로 찾은 .NET 원격 실행 결함, 위험도 9.8점 패치"
date: 2026-12-09T09:00:00+09:00
category: agents
sources:
  - name: OpenAI — Scaling a coordinated response to critical vulnerabilities
    url: https://openai.com/index/vulnerability-response-with-ai
    published: 2026-12-08T18:00:00+00:00
  - name: X (@OpenAI)
    url: https://x.com/OpenAI/status/2130429982266843333
  - name: CyberScoop — Microsoft December Patch Tuesday fixes 1,329 vulnerabilities
    url: https://cyberscoop.com/microsoft-december-2026-patch-tuesday-1329-vulnerabilities/
  - name: Techmeme — Microsoft's December Patch Tuesday fixes 1,329 flaws
    url: https://www.techmeme.com/261208/p54#a261208p54
tweet:
  author: OpenAI
  handle: OpenAI
  text: "Microsoft just patched a serious vulnerability in .NET Framework on Windows that @SLCyberSec discovered using Codex and our Daybreak models, with OpenAI coordinating the response."
  url: https://x.com/OpenAI/status/2130429982266843333
---

마이크로소프트가 12월 8일 정기 보안 업데이트(패치 화요일)에서 .NET 프레임워크의 치명적 원격 코드 실행 결함을 고쳤어요. 이 결함은 보안업체 서치라이트 사이버(Searchlight Cyber)의 애덤 퀘스(Adam Kues)가 오픈AI의 코덱스(Codex)와 보안용 모델 데이브레이크(Daybreak)를 써서 찾았어요. 마이크로소프트가 매긴 위험도는 10점 만점에 9.8점이에요.

사이버스쿱(CyberScoop)에 따르면 이 결함은 IIS 웹서버와 ASP.NET 프레임워크를 함께 쓰는 환경에서 로그인 없이 HTTP 요청 한 번으로 코드를 실행할 수 있게 해요. 메모리 오류가 아닌 논리 결함이고, 기본 설정 그대로인 새 윈도우에서도 재현됐으며 윈도우 서버 2012부터 2025까지 영향을 받는다고 서치라이트는 밝혔어요. 오픈AI는 결함을 넘겨받아 코덱스로 익스체인지(Exchange)와 셰어포인트(SharePoint) 서버를 분석했는데요. 시험한 익스체인지에선 로그인 없이, 셰어포인트에선 콘텐츠 편집 권한이 있어야 공격이 됐다고. 같은 결함이라도 제품마다 위험이 달라 어느 서버부터 막을지가 바뀐다는 설명이에요.

예전엔 사람이 버전·설정별로 소프트웨어를 깔고 비교하며 하던 일을 AI가 맡는 그림인데요. 오픈AI는 AI 덕에 수십 년 된 소프트웨어에서 결함이 더 많이 발견될 것이고, 공격자도 같은 능력을 갖게 돼 방어자의 시간이 줄고 있다고 봤어요. 이번 달 마이크로소프트가 고친 결함은 1,329개로, 올해 누적은 6,861개라고 사이버스쿱은 전했어요. 다만 서치라이트와 오픈AI는 상세 기술 분석은 당분간 공개하지 않기로 했어요.
