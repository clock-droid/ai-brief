---
title: "구글 사이버 방어 모델 '제미나이 티타늄'…48시간에 제로데이 100개 넘게"
date: 2026-12-17T03:00:00+09:00
category: models
sources:
  - name: Google — Introducing Gemini Titanium for frontier cyber defense
    url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/
    published: 2026-12-16T16:00:00+00:00
  - name: X (@sundarpichai)
    url: https://x.com/sundarpichai/status/2133230996388827377
  - name: X (@demishassabis)
    url: https://x.com/demishassabis/status/2133243450736730354
  - name: "Techmeme — Google unveils Gemini Titanium, its new frontier cybersecurity model"
    url: https://www.techmeme.com/261216/p49#a261216p49
    published: 2026-12-16T16:10:03+00:00
  - name: OpenAI — Dynamic Weird Machine Programming (배경)
    url: https://openai.com/index/dynamic-weird-machine-programming
    published: 2026-12-15T18:00:00+00:00
tweet:
  author: Sundar Pichai
  handle: sundarpichai
  text: "Gemini Titanium is our new frontier cybersecurity model with state-of-the-art performance built for the hardest security tasks. It excels across seven core cyber defense capabilities: vulnerability discovery, exploitation, penetration testing, patching, reverse engineering… pic.twitter.com/DpMOXZnTLo"
  url: https://x.com/sundarpichai/status/2133230996388827377
---

구글(Google)이 12월 16일 사이버 보안 전용 모델 '제미나이 티타늄(Gemini Titanium)'을 공개했어요. 누구나 쓰는 모델이 아니라, 심사를 통과한 보안 회사·핵심 기반시설 운영자·동맹국 정부만 새 등급 '페어윈드 비컨(Fairwind Beacon)'을 통해 쓸 수 있어요. 구글은 외부 연구자 다섯 팀에게 48시간 써 보게 했더니 인터넷 곳곳의 핵심 시스템에서 제로데이 취약점(아직 알려지지 않아 패치가 없는 결함) 100개 넘게를 찾아 신고했다고 밝혔어요.

**왜 아무나 못 쓰게 했어?**

취약점을 찾는 능력과 그걸 공격에 쓰는 능력은 사실상 같은 기술이라서예요. 티타늄은 취약점 발견·익스플로잇(실제 공격 코드 작성)·침투 시험·패치·악성코드 역분석·보안관제·AI 레드팀까지 일곱 가지를 하도록 학습됐는데, 이 중 역분석·기업 보안관제·AI 레드팀 세 가지는 기존 제미나이에 없던 능력이라고. 구글은 화학·생물·핵 관련 보호 장치는 그대로 켜 두고, 사이버 오용 차단만 승인된 보안 시험에 맞춰 풀 수 있게 했다고 설명했어요. 하루 전 오픈AI(OpenAI)도 GPT-6 사이버로 까다로운 취약점을 실행 중에 고쳐 가며 뚫었다는 연구를 냈는데요. 공격용으로도 쓰일 만한 능력이 나오면서 회사들이 사용자를 가려 내놓는 흐름이에요.

**얼마나 잘해?**

구글 발표에 따르면 크롬(Chrome) 보안팀 시험에서 같은 급 경쟁 모델보다 검증된 취약점을 5배 많이 찾았고, 그중 140개는 처음 알려진 것이었어요. 클라우드 보안사 위즈(Wiz) 시험에선 이전 에이전트들이 370시간 넘게 돌려 치명적 결함을 하나도 못 찾은 대상에서, 단서 발견부터 인증 없는 클라우드 접근까지 15분 만에 이어 붙였다고. 크롬 자바스크립트 엔진을 실제로 장악하는 시험(ExploitBench PLUS)은 63.5%, 취약점 찾기 시험(SEC-bench Pro)은 92.2%를 기록했어요. 가격은 입력 100만 토큰당 6달러, 출력 30달러예요.

**어디까지 믿어도 돼?**

수치는 대부분 구글과 협력사가 직접 잰 것이고, 48시간에 찾은 100여 개 제로데이도 책임 있는 공개 절차를 밟는 중이라 아직 내용이 공개되지 않았어요. 데미스 허사비스(Demis Hassabis) 구글 딥마인드 CEO는 사이버 방어가 "시급한 우선순위"라고 했고, 구글은 앞으로 코드메인더(CodeMender) 같은 에이전트를 통해 사용 범위를 넓히겠다고 했어요.
