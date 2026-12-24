---
title: "8억 파라미터 'Dexter-1', AI 에이전트 마우스 전담"
date: 2026-12-24T12:00:00+09:00
category: agents
sources:
  - name: Steelman Labs — Dexter-1 (허깅페이스)
    url: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
  - name: GeekNews — Dexter-1 - AI 에이전트의 마우스 조작을 전담하는 8억 파라미터 모델
    url: https://news.hada.io/topic?id=39592
    published: 2026-12-24T00:40:02+00:00
  - name: Steelman Labs 블로그 — Dexter-1 0.8B
    url: https://steelmanlabs.com/blog/dexter-1-08b
---

스타트업 스틸먼 랩스(Steelman Labs)가 AI 에이전트의 마우스 조작만 맡는 8억 파라미터 모델 'Dexter-1'을 아파치 2.0 라이선스로 공개했어요. 큰 언어모델이 할 일을 정하면, Dexter가 실시간 화면을 보며 커서를 옮기고 클릭·드래그·스크롤을 해요.

지금까지 화면을 다루는 에이전트는 대개 언어모델이 "좌표 (x, y) 클릭" 같은 도구 호출 문장을 써서 마우스를 움직였어요. Dexter는 이런 글 단계를 건너뛰고 다음 커서 위치와 동작을 바로 예측하는 시각-언어-행동(VLA) 모델이에요. 로봇 팔을 움직이는 모델을 마우스에 옮긴 셈인 것. 현재 화면, 커서 주변 확대 이미지, 최근 2초 마우스 기록을 보고, 한 번 예측으로 33ms 간격 마우스 상태 4개를 내서 빠른 GPU에선 약 133ms마다 다음 동작을 정해요.

회사가 낸 화면 조작 벤치마크 ComponentBench 결과는 이래요. GPT-6.2 Sol에 Dexter를 붙이면 통과율 98.9%에 과제당 평균 9.1초가 걸렸어요. 사람은 100%·4.8초, 브라우저 유즈(Browser-Use)와 제미나이 3 플래시 조합은 95.2%·46.2초였다고. 통과율은 비슷해도 속도가 다섯 배쯤 빠른 것.

다만 회사 자체 측정이고, 과제가 끝났는지 판단하는 데는 약하다고 스스로 밝혔어요. 애플 실리콘에서는 한 단계에 700ms 넘게 걸려 일부 동작이 실패할 수 있고, 공식 예시는 RTX 4090급 GPU 기준이에요.
