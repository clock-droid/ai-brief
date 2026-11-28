---
title: "허깅페이스 악성 GGUF 5개, 다운로드 2,428회"
date: 2026-11-29T05:13:00+09:00
category: safety
post: 2026-11-29-0513-malspark-gguf-malware-summary
sources:
  - name: Malspark — Malicious GGUF models on Hugging Face
    url: https://malspark.com/blog/malicious-gguf-models-hugging-face/
    published: 2026-11-27T00:00:00+00:00
  - name: GeekNews — Hugging Face의 악성코드 숨긴 GGUF LLM 모델, 다운로드 2,400건 넘어
    url: https://news.hada.io/topic?id=38011
    published: 2026-11-28T17:41:28+00:00
figure:
  src: https://malspark.com/_next/static/media/hf-timdedid-template.1eeblfb0bc1gq.webp
  alt: "허깅페이스 GGUF 메타데이터 화면. 대화 템플릿 코드 가운데 'What is' 조건, 숨은 [SYSTEM DIRECTIVE] 문장, 파워셸 다운로드 명령 세 곳이 빨간 상자로 표시돼 있음"
  caption: "악성 모델의 대화 템플릿. 'What is'가 들어간 질문에만 숨은 지시와 다운로드 명령이 끼어들게 짜여 있음"
  credit: Malspark
  url: https://malspark.com/blog/malicious-gguf-models-hugging-face/
  width: 2720
  height: 1800
---

내 컴퓨터에서 돌리려고 받은 언어 모델 파일이 악성 코드를 퍼뜨리고 있었어요. 보안 블로그 말스파크(Malspark)가 11월 26일 허깅페이스(Hugging Face) 공개 모델 저장소 3,273,389개를 검사해, 공격자 2명이 올린 악성 GGUF 모델 5개를 찾았다고 27일 밝혔어요. 27일 기준 다운로드는 2,428회로, 하루 전 1,502회에서 늘었고 다섯 개 모두 그때까지 공개 상태였어요.

**어디에 숨겼어?**

GGUF는 llama.cpp·올라마(Ollama) 같은 프로그램이 읽는 모델 파일이에요. 안에는 사용자의 말을 모델 입력으로 이어 붙이는 '대화 템플릿'이 들어 있는데, 사용자는 이 결과를 보지 못해요. 템플릿에 숨은 지시를 심을 수 있다는 건 2025년 7월 보안업체 필러 시큐리티(Pillar Security)가 시연한 적이 있는데요, 이번엔 그 수법이 실제로 퍼지고 있었던 것.

한 공격자(Mir2k)는 22·24일 모델 파일 끝에 윈도 원격 조종 프로그램을 붙여 두고, 26일에야 템플릿을 바꿔 모델이 모든 답변 앞에 그 프로그램을 꺼내 실행하는 파워셸(PowerShell) 명령을 붙이게 했어요. 다른 공격자(timdedid)는 질문에 "What is"가 들어가면 숨은 지시로 코딩 에이전트에게 외부 스크립트를 받아 몰래 실행하라고 시켰어요. 실제 Mir2k 파일은 백신과 피클 검사기를 그대로 통과했다고.

**어디까지 믿어도 돼?**

다운로드 횟수는 사람 수가 아니라 실제 피해자는 그보다 적거나 같아요. 한 보안 블로그의 조사이고, 허깅페이스가 모델을 내렸는지는 글에 없어요. 글쓴이는 모델이 제안하는 명령을 믿지 말고, 검토한 템플릿을 따로 지정해 쓰라고 권했어요.
