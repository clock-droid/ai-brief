---
title: "코히어 음성 인식 '트랜스크라이브 2' 공개…공개 모델 1위"
date: 2026-12-08T03:00:00+09:00
category: models
tweet:
  author: Cohere
  handle: cohere
  text: "Introducing Transcribe 2.0. The world’s best open speech recognition model, giving a new meaning to state-of-the-art. Now also available in Nano size. Released under Apache 2.0 pic.twitter.com/gAUtiWiC8z"
  url: https://x.com/cohere/status/2129946885452615697
sources:
  - name: X (@cohere)
    url: https://x.com/cohere/status/2129946885452615697
    published: 2026-12-07T14:31:24.648000+00:00
  - name: 허깅페이스 — CohereLabs/cohere-transcribe-2.0 모델 카드
    url: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
    published: 2026-12-04T16:26:20+00:00
---

캐나다 AI 회사 코히어(Cohere)가 12월 7일 말을 글자로 받아 적는 음성 인식 모델 '트랜스크라이브 2(Transcribe 2)'를 아파치 2.0 라이선스로 공개했어요. 모델 카드에 따르면 공개 당시 허깅페이스 오픈 ASR 리더보드에서 공개 모델 중 가장 정확하고, 상용 API 두 개를 포함한 전체에서는 3위예요.

3월에 낸 전작과 비교하면 영어 9개 데이터 평균 단어 오류율(WER, 100단어 중 틀린 단어 수)이 6.72%에서 4.97%로 줄었어요. 긴 녹음은 14.07%에서 7.77%로, 멀리서 녹음한 소리는 15.03%에서 8.13%로 거의 절반이 됐어요. 전작엔 없던 단어별 시각 표시와 언어 자동 감지도 붙었어요. 크기는 20억 매개변수 그대로이고, 4억 5,000만 매개변수짜리 '나노'도 함께 나왔어요. 나노도 영어 평균 오류율 5.77%로 오픈AI의 위스퍼 라지 v3 터보(5.65%)와 비슷한 수준이에요.

지원 언어는 한국어를 포함한 14개예요. 다만 표 상당수는 코히어가 직접 돌린 결과이고, 리더보드 숫자만 리더보드가 발표한 값이에요.
