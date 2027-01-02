---
title: "아르민 로나허 \"에이전트에게 환각은 가설\"…처음 보는 언어 5분 만에 익혀"
date: 2027-01-02T12:00:00+09:00
category: agents
sources:
  - name: Armin Ronacher — Agents Don't Hallucinate
    url: https://lucumr.pocoo.org/2027/1/1/agents-dont-hallucinate/
    published: 2027-01-01T00:00:00+00:00
  - name: GeekNews — AI 에이전트는 환각을 일으키지 않는다
    url: https://news.hada.io/topic?id=40165&utm_source=geeknews&utm_medium=rss&utm_campaign=news
    published: 2027-01-02T00:02:06+00:00
  - name: Wikipedia — Flask (web framework) (배경)
    url: https://en.wikipedia.org/wiki/Flask_(web_framework)
---

파이썬 웹 프레임워크 플라스크(Flask)를 만든 개발자 아르민 로나허(Armin Ronacher)가 1월 1일 블로그에서, 도구로 확인하며 되풀이하는 에이전트에게 환각은 치명적 오류가 아니라 "버리는 토큰"일 뿐이라고 주장했어요. 근거로 든 건 직접 해 본 실험이에요.

그는 자기가 만든 장난감 언어(mlang)의 컴파일된 실행 파일 하나만 클로드 오퍼스 5.6 에이전트에 줬어요. 소스도 문서도 없었는데요. 에이전트는 `--help`를 돌리고 실행 파일 속 문자열을 뽑아 키워드·오류 메시지·내장 표준 라이브러리를 읽은 뒤, 헬로 월드를 컴파일했어요. 함수를 인자로 넘기는 특수 문법은 여러 번 틀렸지만, 위치를 바꿔 가며 토큰을 넣어 보고 오류를 묶어 비교하는 스크립트를 짜서 맞는 형태를 찾아냈다고. 약 5분 만에 예제 프로그램과 문서 초안이 나왔고, 딥시크 V4.1 플래시도 다른 길로 비슷한 시간에 해냈다고 해요.

첫 문서엔 틀린 설명도 있었어요('unit'엔 리터럴이 없다고 썼지만 `()`가 됨). 그런데 그 문서로 새 세션을 열어 프로그램을 짜게 하자 대부분이 테스트로 바로잡혔다고. 로나허는 그래서 좋은 오류 메시지, 인터프리터, Lean 같은 검증 도구가 에이전트 성능을 좌우한다며 "'LLM은 그거 못 해'를 기본 입장으로 둬선 안 된다"고 썼어요. 다만 같은 능력이 바깥에서 두드려 보기만 한 남의 시스템을 공격하는 데도 똑같이 쓰일 수 있다고 경고했어요.
