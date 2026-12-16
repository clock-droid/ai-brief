---
title: "AI 쓴 CT 판독문 81~93%에 중대 오류"
date: 2026-12-17T00:00:00+09:00
category: medicine
sources:
  - name: RadAIBench — Why impressive radiology AI scores fall apart on real CT reports
    url: https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/
    published: 2026-12-09T00:00:00+00:00
  - name: GeekNews — 범용 AI가 작성한 CT 종합 판독문의 81~93%에서 중대 오류 발견
    url: https://news.hada.io/topic?id=39112
    published: 2026-12-16T12:33:56+00:00
figure:
  src: https://radaibench.org/specialty-quadrant.png
  alt: "진료과별 소득과 흔히 가정되는 AI 대체 가능성을 네 칸에 나눈 그림. 영상의학과가 오른쪽 위 칸에 있고, 팔다리 골절 90% 탐지와 CT 판독문 70건 중 13건만 오류 없음이 적혀 있음"
  caption: "흔히 'AI가 대체할 고소득 진료과'로 꼽히는 영상의학과와 벤치마크 결과를 대비한 그림. 골절은 90% 잡아도 오류 없는 CT 판독문은 70건 중 13건"
  credit: RadAIBench
  url: https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/
  width: 1200
  height: 680
---

AI가 영상 속 특정 이상 소견은 잘 찾아도, 의사처럼 CT 판독문 전체를 쓰게 하면 대부분 중대한 오류가 나온다는 측정이 나왔어요. 가장 나은 GPT-6.3 아스트라(Astra)도 흉부·복부 CT 70건 중 중대 오류 없는 판독문이 13건이었어요.

**어떻게 시험했어?**

호주·뉴질랜드 영상의학회 전문의(FRANZCR) 마크 베킷(Mark Bekhit)이 운영하는 공개 벤치마크 RadAIBench가 12월 9일 올리고 15일 갱신한 글에서 결과를 정리했어요. 범용·의료 특화 AI 8종을 X선·CT·MRI 356건으로 비교했는데요. '골절이 있나?'처럼 소견 하나의 유무만 물으면 상위 모델이 팔다리 X선 골절의 약 90%를 찾았고, CT에서도 흉수나 심장비대처럼 뚜렷한 소견은 잘 맞혔어요. 그런데 같은 CT 70건으로 판독문을 통째로 쓰게 하자 결과가 달라졌어요.

**판독문은 얼마나 틀렸어?**

중대 오류는 조치가 필요한 소견을 빠뜨리거나, 없는 이상을 지어내거나, 위치를 틀린 경우예요. 판독문 중 중대 오류가 하나 이상 있는 비율은 GPT-6.3 아스트라 81.4%, 클로드 페이블(Fable) 5.2 88.6%, GPT-6.2 아스트라 90.0%, 제미나이 4 네온(Neon) 92.9%였어요. 3D 영상 전체를 받는 엔비디아 전문 모델 NV-Reason-CT도 95.7%였고요. 모델 5종은 CT 한 건당 평가 항목 밖의 중요한 소견을 평균 1.4~1.9건 놓치고, 없는 소견을 0.9~2.1건 만들었어요. 추론 강도를 '낮음'에서 '높음'으로 올려도 GPT-6.3 아스트라의 오류 없는 판독문은 11건에서 13건으로 느는 데 그쳤어요.

**어디까지 믿어도 돼?**

범용 모델에는 CT 단면 48장을 묶은 이미지 12장만 줬고, 채점도 AI(클로드 오퍼스 5.5)가 기존 판독문과 비교해 했다는 한계가 있어요. 다만 RadAIBench는 11월 미국 영상의학 학술지(AJR)에 실린 별도 감사에서 3D CT 전용 모델 메를린(Merlin)의 판독문도 50건 중 31건(62%)에 중대 오류가 있었다고 함께 소개했어요. 사이트는 지금의 영상 AI가 선별·보조에는 쓸모 있어도 단독 판독과는 거리가 멀다고 봤어요.
