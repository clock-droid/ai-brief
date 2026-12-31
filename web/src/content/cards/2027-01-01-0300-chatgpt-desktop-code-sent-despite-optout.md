---
title: "\"챗GPT 데스크톱, 분석 꺼도 미커밋 코드 전송\" 주장"
date: 2027-01-01T03:00:00+09:00
category: safety
sources:
  - name: Mooth — ChatGPT Desktop privacy switch bypass (클라크 홀턴)
    url: https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass
    published: 2026-12-31
  - name: GeekNews — ChatGPT Desktop, 학습과 분석을 꺼도 로컬 코드가 전송될 수 있음
    url: https://news.hada.io/topic?id=40081
    published: 2026-12-31T16:37:44+00:00
---

앤트로픽의 기기 검사 논란이 이어지는 사이, 이번엔 OpenAI 쪽 데스크톱 앱에서 개인정보 설정이 지켜지지 않는다는 주장이 나왔어요. 보안 업체 무스(Mooth)의 클라크 홀턴(Clark Holton)은 12월 31일, 맥용 챗GPT 데스크톱(ChatGPT Desktop, 빌드 26.1218.102019)에서 모델 학습과 분석을 모두 끄고 테스트용 깃 저장소에서 "hi" 한 마디만 입력했는데도, 아직 커밋하지 않은 코드와 추적하지 않는 파일 내용이 약 2초 만에 OpenAI 분석 서버로 갔다고 밝혔어요.

**왜 설정이 안 먹혔어?**

앱 안의 코딩 에이전트 코덱스(Codex)는 두 층으로 돼 있어요. 실제 모델과 통신하는 러스트(Rust) 런타임은 분석 끄기 설정을 지켜 코드를 보내지 않았는데, 화면을 그리는 일렉트론(Electron) 앞단이 별도 경로로 작업 내역('codex_turn_diff_event')을 보냈다는 것. 이 함수는 로그인 방식만 확인하고 분석·학습 설정은 보지 않았다고 해요. 한 턴에 파일 최대 256개, 1MiB까지 평문 JSON으로 갔고, 깃 제외 규칙(.gitignore)은 따랐지만 민감한 파일 이름 거르기나 비밀값 가리기는 없었어요. 실험에선 가짜 AWS·스트라이프 키가 든 .env.local 파일까지 실렸고, 코덱스 밖 편집기에서 만든 파일이나 취소된 턴에서도 전송됐다고.

**누구에게 해당돼?**

홀턴에 따르면 무료·플러스·프로와 데이터 무보관(ZDR)이 아닌 팀 계정이 대상이고, ZDR 기업 계정과 따로 설치하는 코덱스 명령줄 도구, API 키 방식은 해당하지 않아요. 서버는 이벤트를 받았다는 응답(HTTP 200)을 돌려줬지만, 받은 내용을 얼마나 보관하는지, 학습에 쓰는지는 확인하지 못했다고 했어요. 다만 한 연구자의 단일 빌드 분석이고, OpenAI는 아직 답하지 않았어요.
