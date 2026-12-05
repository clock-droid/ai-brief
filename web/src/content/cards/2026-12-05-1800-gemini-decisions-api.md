---
title: "구글 '제미나이 디시전스 API'…판정 한 번에 50~100ms"
date: 2026-12-05T18:00:00+09:00
category: models
sources:
  - name: X (@GoogleAIStudio) — Google AI Studio
    url: https://x.com/GoogleAIStudio/status/2128941754313269431
    published: 2026-12-04T19:57:22+00:00
tweet:
  author: Google AI Studio
  handle: GoogleAIStudio
  text: "new guide: getting started with the Gemini Decisions API why use it: - calibrated yes/no, choice, and rubric scores (up to 1,000 per call) - fast (50-100 ms) compute, low cost ($0.10/1M input, $0 output) - multimodal: text, images, audio, video, PDFs https://t.co/vyYcQFLt4d"
  url: https://x.com/GoogleAIStudio/status/2128941754313269431
---

구글 AI 스튜디오가 12월 4일, 글을 생성하지 않고 '판정'만 내려 주는 '제미나이 디시전스 API(Gemini Decisions API)' 사용 안내서를 공개했어요. 예/아니오, 보기 중 고르기, 채점 기준(루브릭)에 따른 점수를 '보정된(calibrated)' 값으로 돌려준다는 게 핵심이에요.

보정(calibration)이란 모델이 내놓은 확률이 실제로 맞는 비율과 들어맞게 한다는 뜻이에요. "80% 확신"이라고 한 판정이 열에 여덟 번쯤 맞는 식이에요. 구글이 밝힌 숫자로는 한 번 호출에 판정 최대 1,000개, 처리 시간 50~100밀리초이고, 요금은 입력 100만 토큰당 0.10달러에 출력은 무료예요. 글뿐 아니라 이미지·오디오·영상·PDF도 넣을 수 있어요.

다만 공식 계정의 짧은 소개 글 기준이고, 보정이 얼마나 정확한지에 대한 구글의 측정치나 외부 평가는 아직 확인하지 못했어요.
