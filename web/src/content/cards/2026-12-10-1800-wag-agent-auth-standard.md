---
title: "앤트로픽·OpenAI·옥타, AI 에이전트 '개별 출입증' 표준 WAG"
date: 2026-12-10T18:00:00+09:00
category: agents
sources:
  - name: AI타임스 — 앤트로픽·오픈AI, AI 에이전트용 개방형 인증 표준 'WAG' 개발
    url: https://www.aitimes.com/news/articleView.html?idxno=218300
    published: 2026-12-10T07:20:00+00:00
  - name: IETF — Workload Authorization Grant (draft-carleton-workload-authz-grant)
    url: https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/
---

앤트로픽이 OpenAI·옥타(Okta)·핑 아이덴티티(Ping Identity)·디팩토(Defakto) 엔지니어들과 함께 만든 AI 에이전트용 인증 표준 'WAG(Workload Authorization Grant)'를 12월 8일(현지 시각) 소개했어요. 에이전트마다 따로 짧은 기간만 쓰는 출입증을 주자는 거예요.

**왜 필요해?**

지금 기업들은 여러 에이전트가 API 키나 서비스 계정 하나를 같이 쓰는 경우가 많아요. 그러면 어느 에이전트가 무엇에 접근했는지 추적하기 어렵고, 필요 이상 권한이 주어지기 쉬우며, 에이전트 하나를 막으려면 키를 바꿔 모든 에이전트가 함께 멈춰요. 사무실 직원 모두가 마스터키 한 개를 돌려 쓰는 셈이에요.

**어떻게 작동해?**

WAG는 웹 로그인에 널리 쓰이는 OAuth 표준 위에 만들어졌어요. IETF에 올라온 초안에 따르면 에이전트가 돌아가는 플랫폼이 "이 에이전트"라고 서명한 증명서를 발급하고, 에이전트는 이를 미리 그 플랫폼을 믿도록 한 번만 설정해 둔 인증 서버에 내밀어 접근 토큰을 받아요. 관리자가 에이전트를 하나씩 등록할 필요가 없고, 에이전트별 기록과 권한 회수가 가능해져요. 앤트로픽의 MCP가 에이전트를 도구·데이터에 잇는 표준이라면, WAG는 그 에이전트가 누구이고 무엇까지 해도 되는지를 확인하는 짝이에요.

데이터독·포스트호그의 MCP 서버가 이미 지원하고, CVS 헬스는 사내 시스템에 에이전트를 잇는 데 쓰고 있어요. 앤트로픽은 '클로드 태그' 공개 베타에 지원을 넣었고, 옥타는 지원을 개발 중이에요. 다만 아직 IETF의 개인 초안 단계라 공식 표준으로 채택된 건 아니에요.
