---
title: "OpenAI \"6월부터 버그로 코드 변경분 전송\" 인정…기능 중단"
date: 2027-01-01T06:00:00+09:00
category: safety
sources:
  - name: X (@thsottiaux)
    url: https://x.com/thsottiaux/status/2138705110570336332
    published: 2026-12-31T18:33:28+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261231/p16#a261231p16
    published: 2026-12-31T19:15:03+00:00
  - name: MLQ.ai — OpenAI confirms June bug made Codex app upload local code changes
    url: https://mlq.ai/news/openai-confirms-june-bug-caused-codex-app-to-upload-local-code-changes-disables-feature/
    published: 2026-12-31T19:33:00+00:00
  - name: Mooth — ChatGPT Desktop privacy switch bypass (클라크 홀턴)
    url: https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass
    published: 2026-12-31
tweet:
  author: Tibo
  handle: thsottiaux
  text: "First, if you have training turned off in Codex, we don’t use your data to train our models. We enforce this on the server, regardless of what the client sends us. We’ve confirmed that this was respected here as well. Now, about the Git diffs. I just…"
  url: https://x.com/thsottiaux/status/2138705110570336332
---

맥용 챗GPT 데스크톱 앱이 분석 설정을 꺼도 아직 커밋하지 않은 코드를 보낸다는 보안 업체 무스(Mooth)의 주장에, OpenAI가 몇 시간 만에 버그였다고 인정했어요. 코덱스(Codex) 책임자 티보 소티오(Thibault Sottiaux)는 12월 31일 X에서 "6월에 코덱스 앱에 버그를 내보냈고, 이 때문에 분석을 꺼도 한 턴이 끝난 뒤 로컬 코드 변경분이 우리 서버로 갔다"고 밝혔어요.

소티오 설명으로는 턴이 끝난 뒤 깃 변경분(diff)을 처리하는 코드가 앱의 다른 분석 기능과 다른 경로를 타서 '분석 끄기' 확인을 건너뛰었다고 해요. 무스가 짚은 원인(화면 쪽 코드가 설정을 보지 않고 'codex_turn_diff_event'를 보냄)과 같은 얘기예요. OpenAI는 해당 기능을 껐고, 서버에서 들어오는 이벤트를 버리도록 바꿨어요. 학습 끄기 설정은 클라이언트가 무엇을 보내든 서버에서 따로 지키고 있어 이번에도 지켜졌고, 받은 변경분은 쓰지 않았다고 했어요. 소티오는 "꽤 안타까운 실수이고 기대할 만한 일이 아니다"라며, 기능 하나가 개인정보 스위치를 우회하지 못하게 설정 확인 방식을 고치고, 놓친 경로가 더 있는지 감사하고, 분석을 켰을 때 무엇을 모으는지 목록을 공개하겠다고 했어요.

반년 가까이 이어진 버그라 그동안 받은 데이터를 지웠는지가 남은 쟁점이에요. 보도마다 이미 지웠다, 지우는 중이다로 갈리고, 소티오 글 전문은 X 로그인이 필요해 직접 확인하지 못했어요. 무스 실험에선 가짜 비밀키가 든 .env.local 파일까지 실렸던 만큼, 실제로 어떤 파일이 얼마나 갔는지는 OpenAI의 감사 결과를 봐야 알 수 있어요.
