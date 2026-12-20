---
title: "구글 '스패너CG', 코딩 에이전트 토큰 최대 50% 절감"
date: 2026-12-20T15:00:00+09:00
category: agents
sources:
  - name: Google Cloud Blog — Cut AI coding agent token costs with code graphs on Spanner
    url: https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner
    published: 2026-12-19T00:00:00+00:00
  - name: AI타임스 — 구글, AI 코딩 토큰 최대 50% 절감 기술 공개
    url: https://www.aitimes.com/news/articleView.html?idxno=218653
  - name: GitHub — cloudspannerecosystem/spannercg
    url: https://github.com/cloudspannerecosystem/spannercg
---

구글 클라우드가 12월 19일, AI 코딩 에이전트가 코드를 찾느라 쓰는 토큰을 줄여 주는 오픈소스 도구 '스패너CG(Spanner code graph)'를 공개했어요. 구글 내부 비교 시험에서 토큰 사용량은 최대 50%, 도구 호출 횟수는 최대 65% 줄었다고 해요.

문제는 에이전트의 '길 찾기' 비용이에요. 구글은 에이전트가 grep·find 같은 검색과 파일 통째 읽기에 턴과 토큰 예산의 40~60%를 쓴다고 짚었는데요. 한번 읽은 파일 내용은 이후 대화마다 다시 모델에 들어가니, 초반 탐색 비용이 갈수록 불어나는 것. 스패너CG는 저장소의 함수 정의·호출 경로·저장소 간 의존 관계를 미리 그래프(지도)로 만들어 구글의 데이터베이스 스패너(Spanner)에 넣어 두고, 에이전트가 파일을 뒤지는 대신 "이 함수를 누가 부르나", "고치면 어디까지 영향이 가나"를 바로 묻게 해요. 원본 코드는 회사 안에 두고 구조 정보만 저장해요. 클로드 코드·코덱스·안티그래비티용 플러그인이 있고, MCP를 지원하는 다른 에이전트에도 붙일 수 있어요.

다만 "최대" 수치이고, 어떤 모델·저장소로 몇 번 시험했는지는 공개하지 않았어요. 구글도 절감 폭이 코드 구조, 언어, 모델의 추론 수준에 따라 달라진다고 밝혔어요. 팀 단위로 쓰려면 유료인 스패너 엔터프라이즈가 필요하고, 개인은 90일 무료 개발자판으로 써 볼 수 있어요.
