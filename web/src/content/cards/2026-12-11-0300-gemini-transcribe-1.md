---
title: "구글 '제미나이 트랜스크라이브 1', 8시간 녹음을 한 번에"
date: 2026-12-11T03:00:00+09:00
category: models
sources:
  - name: Google — Accurate, robust transcription for real-world audio
    url: https://deepmind.google/blog/accurate-robust-transcription-for-real-world-audio/
    published: 2026-12-10T17:06:40+00:00
  - name: X (@GoogleDeepMind)
    url: https://x.com/GoogleDeepMind/status/2131074195765227562
    published: 2026-12-10T17:10:56+00:00
tweet:
  author: Google DeepMind
  handle: GoogleDeepMind
  text: "We’re releasing two new speech-to-text models, Gemini Transcribe 1 and Transcribe Live 1. Built for voice agents and long-form recordings, they help developers and enterprises capture calls and meetings with higher accuracy. pic.twitter.com/9Mv6MMF6Rq"
  url: https://x.com/GoogleDeepMind/status/2131074195765227562
---

구글이 12월 10일 음성을 글자로 받아 적는 모델 두 개, '제미나이 트랜스크라이브 라이브 1(Gemini Transcribe Live 1)'과 '제미나이 트랜스크라이브 1(Gemini Transcribe 1)'을 내놨어요. 하나는 실시간 통화용, 하나는 녹음 파일용인데요. 둘 다 앞 세대(제미나이 3.5 트랜스크라이브)보다 오류가 줄었다고 구글은 밝혔어요.

**두 모델은 뭐가 달라?**

라이브 1은 말하는 동안 바로 받아 적는 스트리밍 모델이에요. 음성 상담원(보이스 에이전트)이나 전화처럼 음질이 낮은 8kHz 통화, 주변이 시끄러운 상황에서 "네" 한마디나 계좌번호 같은 숫자·영문 섞인 답을 잡아내는 데 맞췄다고. 88개 언어를 지원해요.

트랜스크라이브 1은 이미 녹음된 파일을 처리해요. 최대 8시간짜리 녹음을 한 번에 받아 단어마다 시각(타임스탬프)을 붙이고, 15분 이하 녹음에선 말한 사람을 최대 8명까지 구분해요. 93개 언어를 지원하고 처리 속도는 앞 세대보다 약 30% 빨라졌다고 해요. 두 모델 모두 약 이름·종목 코드 같은 전문 용어를 최대 1,000개까지 미리 알려 주면 그 철자로 적는 기능이 붙었어요.

**숫자로 보면**

받아쓰기 성능은 보통 단어 오류율(WER, 100단어 중 몇 단어를 틀리나)로 재요. 구글에 따르면 아티피셜 애널리시스(Artificial Analysis) 평가에서 트랜스크라이브 1의 오류율은 2.6%에서 2.2%로 내려갔고, 라이브 1은 스트리밍 오류율 2.6%로 전체 3위였어요. 음성 모델 비교 사이트 보이스 아레나(Voice Arena)에선 라이브 1이 스트리밍 부문 오류율·고유명사 정확도 모두 1위, 녹음 파일 부문은 3위였다고.

개발자는 제미나이 API와 구글 AI 스튜디오에서 바로 쓸 수 있고, 제미나이 앱과 유튜브 자동 자막(쇼츠 포함)에도 들어가요. 크롬과 안티그래비티에도 차례로 적용돼요.

다만 순위와 오류율은 구글이 고른 외부 평가를 구글이 전한 것이고, 경쟁 모델과 같은 조건에서 잰 독립 비교는 아직 많지 않아요.
