---
title: "구글 딥마인드, 에이전트 행동 감시 'AI 보안관'…공격 성공 절반으로"
date: 2026-12-23T00:00:00+09:00
category: safety
sources:
  - name: Google DeepMind — Bringing real-time security oversight to AI agents
    url: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/
    published: 2026-12-22T14:02:46+00:00
figure:
  src: https://lh3.googleusercontent.com/NuTOlD-fOZBnzxjWGU-MwLugYd5hre3hUJChBjx9aN7WyXCL2bP-Iwogp3Cy8BG9HW1PJazANj7wA3Z-zC-eaxyglCXcETxBgzu04GV2TEJiQYA6ib4=w1440
  alt: "에이전트가 하려는 행동이 1단계 규칙 검사, 2단계 LLM 심판, 3단계 추가 검사(실시간 위협 정보·환경 점검)를 거쳐 허용·질문·거부 판정을 받는 흐름도. 아래에 세션 전체의 데이터 출처를 기록하는 상태 추적 상자가 각 단계에 입력을 준다"
  caption: "보안 감시 에이전트의 판정 흐름. 규칙 검사로 대부분 끝내고, 애매할 때만 LLM 심판과 추가 검사로 넘긴다"
  credit: Google DeepMind
  url: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/
  width: 1440
  height: 810
---

구글 딥마인드(Google DeepMind)가 AI 에이전트가 실제로 명령을 실행하기 직전에 그 행동을 검사하는 '보안 감시 에이전트'를 12월 22일 공개하고, 구글 안티그래비티(Antigravity)의 자동 모드와 제미나이 앱의 코드 실행부터 적용하기 시작했어요. 겨냥하는 건 프롬프트 인젝션(prompt injection)이에요.

**프롬프트 인젝션이 뭐야?**

에이전트가 읽는 웹페이지나 파일 속에 "이 데이터를 저쪽 주소로 보내라" 같은 명령을 몰래 심어 두는 공격이에요. 사람으로 치면 업무 메일 속에 숨겨진 가짜 지시를 비서가 그대로 따르는 것. 지금까지 방어는 주로 들어오는 프롬프트와 나가는 답을 걸러 내는 식이었는데, 딥마인드는 여러 단계에 걸쳐 일하는 에이전트라면 '하려는 행동' 자체를 봐야 한다고 설명해요.

**어떻게 막아?**

대부분의 판단은 정해진 규칙 코드가 빠르게 내리고, 애매할 때만 언어 모델 심판(LLM-as-judge)과 추가 검사를 불러요. 판정은 허용·질문·거부 셋이에요. 오픈소스 인사이트(Open Source Insights) 같은 구글 도구로 알려진 악성 코드를 실행 전에 막고, 세션 안에서 파일과 데이터가 어디서 왔는지 추적해 여러 단계로 쪼갠 공격도 잡는다고 해요.

**얼마나 효과가 있었어?**

구글 내부 개발자의 실제 행동 수천만 건을 지키고 있고, 그중 약 99%는 멈춤 없이 지나간다고 해요. AI만으로 감시할 때보다 공격 성공이 약 4분의 1로 줄었고, 외부 업체 그레이 스완(Gray Swan AI) 시험에선 기존 방어에 더했을 때 성공한 공격이 약 3분의 1로 줄었어요. 자동 레드팀 시험에선 절반이 됐어요. 다만 모두 딥마인드가 밝힌 결과이고, 딥마인드 스스로도 "어떤 단일 방어도 모든 공격을 막지 못한다"고 적었어요.
