---
title: "하버드 'ToolUniverse', AI 과학자용 도구 표준 공개…API 454개·스킬 130여 개"
date: 2026-12-07T21:00:00+09:00
category: science
sources:
  - name: "Nature Methods — ToolUniverse: an open platform for democratizing AI scientists"
    url: https://www.nature.com/articles/s41592-026-03412-3
    published: 2026-12-07T11:27:25+00:00
  - name: GitHub — mims-harvard/ToolUniverse
    url: https://github.com/mims-harvard/ToolUniverse
---

하버드 의대 생의학정보학과 연구진이 'AI 과학자'가 과학 도구를 쓰는 방식을 하나로 맞춘 공개 플랫폼 ToolUniverse를 12월 7일 네이처 메소드(Nature Methods)에 실었어요. 'AI 과학자'는 대형언어모델(LLM)이 분석 프로그램·데이터베이스·실험 장비를 직접 불러 쓰며 연구를 수행하는 AI 에이전트를 말해요.

예전엔 이런 에이전트가 대부분 연구실마다 맞춤으로 만들어져 다른 곳에서 다시 쓰기 어려웠어요. 도구마다 입력값, 실행 환경, 호출 방식이 제각각이었기 때문이에요. ToolUniverse는 모든 도구가 따르는 공통 규격을 정했어요. 도구마다 쓰임새를 자연어로 적고, 입력·출력의 이름과 형식을 정한 스키마를 두고, 같은 호출 형식으로 파이썬 라이브러리든 머신러닝 모델이든 실험 장비든 실행되게 한 것. 2026년 7월 기준 외부 API·서비스 454개와 소프트웨어 패키지 167개를 담았고, 130개 넘는 '과학 스킬'로 묶어 쓸 수 있어요. 단백질·핵산 서열, 분자 구조, 현미경 이미지, 생물학 네트워크까지 다뤄요.

코드는 아파치 2.0 라이선스로 공개됐고 `pip install tooluniverse`로 설치하거나 MCP(에이전트와 도구를 잇는 표준 규약) 커넥터로 붙일 수 있어요. 다만 이번 글은 짧은 서신(Correspondence) 형식이라 성능 비교와 사례는 보충 자료에 있고, 이번에는 그 숫자까지 확인하지 못했어요.
