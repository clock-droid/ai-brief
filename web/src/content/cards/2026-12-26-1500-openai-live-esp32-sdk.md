---
title: "OpenAI, 손바닥 보드에 GPT-Live 1.2 넣는 실험 SDK"
date: 2026-12-26T15:00:00+09:00
category: tech
sources:
  - name: GitHub — openai/openai-live-esp32
    url: https://github.com/openai/openai-live-esp32
    published: 2026-12-25T00:00:00+00:00
  - name: GitHub — openai-live-esp32 커밋 기록
    url: https://github.com/openai/openai-live-esp32/commits/main
  - name: X (@aehyok)
    url: https://x.com/aehyok/status/2136645195802546525
    published: 2026-12-26T02:08:06+00:00
  - name: OpenAI — Introducing GPT‑Live‑1.2 with full-duplex video (배경, 카드 2026-12-19-0300-gpt-live-1-2-video)
    url: https://openai.com/index/introducing-gpt-live-1-2/
    published: 2026-12-18T08:00:00+00:00
  - name: Wikipedia — ESP32 (배경)
    url: https://en.wikipedia.org/wiki/ESP32
---

OpenAI가 작은 마이크로컨트롤러 보드에서 실시간 음성 AI를 돌리는 실험용 SDK를 깃허브에 공개했어요. 저장소 이름은 openai-live-esp32인데요. 와이파이에 연결한 ESP32 보드가 컴퓨터나 직접 차린 서버 없이 OpenAI의 실시간 음성 모델 GPT-Live 1.2와 바로 대화하게 해 줘요. 저장소가 공개로 풀린 건 12월 25일 무렵으로 보이고, 첫 커밋은 10월 26일이에요.

ESP32는 와이파이·블루투스를 갖춘 저가 마이크로컨트롤러로, 사물인터넷 기기에 널리 쓰이는 칩이에요. 이 SDK에서는 보드가 웹RTC로 OpenAI 라이브 API에 직접 붙어 소리(Opus)를 주고받아요. 기본 음성 모델은 gpt-live-1.2이고, 검색이나 사진 분석처럼 오래 걸리는 일은 gpt-6-luna에 넘기는 구조예요. 웨이브셰어 원형 화면 보드, 카메라와 고개를 돌리는 모터가 달린 M5스택 스택찬 등 6종의 예제가 있고, 26일에는 중국어·일본어 자막 표시도 들어갔어요. 18일 GPT-Live 1.2가 나오자 기본 모델을 바로 바꾸고 영상 입력도 선택 기능으로 붙였어요.

다만 OpenAI는 README에서 "공식 지원하지 않는 실험 프로젝트"이자 안정성 보장이 없는 개념 증명이라고 못 박았어요. 메아리 제거나 끊긴 소리 보정도 아직 없다고 밝혔어요.
