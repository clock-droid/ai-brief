---
title: "구글 '제미나이 디시전 2' 출시…판정 지수 13점 ↑, 값은 그대로"
date: 2026-12-16T09:00:00+09:00
category: models
sources:
  - name: Google — Gemini Decision 2
    url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/
    published: 2026-12-15T21:49:25+00:00
  - name: X (@Google)
    url: https://x.com/google/status/2132956217354133912
    published: 2026-12-15T21:49:25+00:00
  - name: X (@OfficialLoganK)
    url: https://x.com/officiallogank/status/2132956441120309701
    published: 2026-12-15T21:50:18+00:00
  - name: X (@ArtificialAnlys)
    url: https://x.com/artificialanlys/status/2132957140881141978
    published: 2026-12-15T21:53:05+00:00
  - name: X (@GoogleAIStudio) — 디시전스 API 안내 (배경)
    url: https://x.com/GoogleAIStudio/status/2128941754313269431
    published: 2026-12-04T19:57:22+00:00
tweet:
  author: Google
  handle: Google
  text: "We're releasing Gemini Decision 2, our latest decision model. It’s frontier on the @ArtificialAnlys Decision Index (+13 points) with native text, image, audio, video, and PDF support. Faster than Gemini Decision 1, at the same $0.10/1M input tokens and $0 output. pic.twitter.com/BiFYSgaGxe"
  url: https://x.com/google/status/2132956217354133912
figure:
  src: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-decision-2__table__light_.width-1200.format-webp.webp
  alt: "제미나이 디시전 2와 다른 판정 모델의 벤치마크 점수 표"
  caption: "구글이 공개한 판정 모델 벤치마크 표"
  credit: Google
  url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/
---

구글이 12월 15일, 글 대신 '판정'만 내놓는 모델의 두 번째 버전 '제미나이 디시전 2(Gemini Decision 2)'를 출시했어요. 독립 평가 기관 아티피셜 애널리시스(Artificial Analysis)의 판정 지수(Decision Index)에서 79점으로 공동 1위이고, 전작보다 13점 올랐다고 구글은 밝혔어요. 같은 날 앞서 정보 계정 테스팅카탈로그가 출시 준비 중이라고 주장했던 그 모델이에요.

**판정 모델이 뭐야?**

보통 언어 모델은 답을 한 글자씩 생성하는데, 판정 모델은 입력과 미리 정한 질문을 받아 보기마다 확률을 한 번에 돌려줘요. 예/아니오, 객관식, 채점 기준(루브릭) 점수 같은 것이에요. 문서 하나를 넣고 수백 개 질문을 동시에 물을 수 있어 분류·채점·요청 분배(라우팅)에 맞아요. 같은 날 엔비디아도 8B 공개 판정 모델 '네모트론 3.5 디시전'을 냈어요.

**뭐가 좋아졌어?**

구글은 여러 단계 추론, 25만 6천 토큰 긴 문맥, 루브릭 채점, 다국어, 이미지·오디오·영상 이해에서 가장 크게 나아졌다고 했어요. 응답 시간은 API 전체 기준 120~170밀리초로 전작보다 빠르고, 값은 입력 100만 토큰당 0.10달러, 출력 무료로 그대로예요. 아티피셜 애널리시스는 확신 정도가 실제 정답률과 얼마나 맞는지 보는 브라이어 점수(Brier score, 낮을수록 좋음)가 0.18에서 0.14로 좋아졌다고 측정했어요. 로건 킬패트릭(Logan Kilpatrick)은 지난달 첫 출시 뒤 API로 300억 건 넘는 판정을 처리했다고 밝혔어요.

다만 구글 클라우드에서는 공개 미리보기, AI 스튜디오에서는 얼리 액세스 단계예요. 세부 벤치마크 수치는 표 그림으로만 공개됐어요.
