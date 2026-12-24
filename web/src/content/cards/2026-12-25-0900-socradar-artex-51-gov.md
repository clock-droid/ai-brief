---
title: "해커 서버 5곳 노출…AI 에이전트, 美 정부기관 51곳 공격"
date: 2026-12-25T09:00:00+09:00
category: safety
post: 2026-12-12-0900-us-states-ai-cyberattack-roundup
sources:
  - name: CyberScoop — Exposed servers reveal how AI agents are going after the US government
    url: https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/
    published: 2026-12-24
  - name: "Techmeme — SOCRadar: hackers used AI agents, mostly via open-source tool ARTEX, to attack or probe 51 US government organizations (CyberScoop)"
    url: https://www.techmeme.com/261224/p24#a261224p24
    published: 2026-12-24T20:30:01+00:00
  - name: "Microsoft Security Blog — Behind the prompts: What agentic attackers' own conversations reveal (배경, 카드 2026-12-24-1800-microsoft-agentic-attackers)"
    url: https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/
    published: 2026-12-23
---

해커가 실수로 인터넷에 열어 둔 서버 5곳에서, AI 에이전트가 미국 정부기관 51곳을 공격하거나 떠보고 방산 협력업체 3곳의 시스템에서 코드를 실행한 기록이 나왔어요. 보안업체 소크레이더(SOCRadar) 위협연구팀이 12월 23일 공개한 분석을 사이버스쿠프(CyberScoop)가 24일 전했어요.

**무엇이 남아 있었어?**

서버엔 에이전트 대화 기록과 직접 짠 스크립트, 훔친 데이터가 그대로 있었어요. 다섯 차례 작전 모두 표적은 사람이 고르고, 스캔·침투·작업 기록은 자율 에이전트가 맡았다고. 대부분 오픈소스 해킹 도구 '아텍스(ARTEX)'로 이뤄졌고 최근 두 달 새 늘었어요. 한 총기 제조사의 열린 파일 업로드 기능을 뚫어 정부·수사기관 이메일 도메인 14개와 연결된 데이터베이스와 백업·업로드 파일 12GB를 가져갔고, 한 연방 보건 부서에선 에이전트가 스스로 관리자 계정을 만들어 비밀번호 해시 14개를 빼냈어요. 국방부 소프트웨어 플랫폼에는 공군 대령을 사칭한 가짜 신원으로 가입해 다중 인증까지 등록했지만, 권한은 낮은 계정에 머물렀다고 해요.

가장 깊이 들어간 건 마이크로소프트 IIS 결함 '네메시스(NemesIIS)'를 쓴 공격이에요. 연방 외교 부서에 웹셸을 심고 데이터베이스 서버 관리자 권한을 얻어 파일 1,221개를 빼냈는데, 그중 120개가 '민감하지만 비밀은 아님(SBU)' 등급이었어요. 반면 정부·군 이메일 도메인 81개의 계정 정보 108쌍은 하나도 통하지 않았다고.

**누가 했어?**

소크레이더는 한 집단으로 지목하지 않았어요. 다섯 작전이 서로 다른 언어를 썼고, 파룩 셰네르(Faruk Şener) 선임 연구원은 "국가가 지시한 증거는 찾지 못했다"며 누구나 받을 수 있는 도구를 개인들이 악용한 모습에 가깝다고 봤어요. 하루 전 마이크로소프트가 노출된 해커 서버로 금융기관 공격을 들여다본 데 이어, 정부기관 쪽 기록이 나온 거예요.

다만 서버 다섯 곳만 본 결과라 전체 규모는 알 수 없고, '공격하거나 떠봤다'에는 실제 침입과 시도가 섞여 있어요. 소크레이더 피드가 12월 21일 집계한 아텍스류 도구 구동 호스트 2만 3,755곳(103개국, 미국 5,840곳)도 피해자가 아니라 도구를 돌리는 서버 수예요. 어떤 AI 모델이 쓰였는지는 나오지 않았어요.
