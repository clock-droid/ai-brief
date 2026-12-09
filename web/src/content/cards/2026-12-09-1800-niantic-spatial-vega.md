---
title: "포켓몬고 회사의 '베가', 사진으로 도시 3D 지도 500배 빨리"
date: 2026-12-09T18:00:00+09:00
category: robotics
sources:
  - name: X (@nianticspatial)
    url: https://x.com/nianticspatial/status/2130347171857748032
    published: 2026-12-08T17:02:00+00:00
  - name: MIT 테크놀로지 리뷰 — The creator of Pokémon Go is building an AI model of the real world
    url: https://www.technologyreview.com/2026/12/08/1151617/creator-pokemon-go-ai-model-real-world/
    published: 2026-12-08T00:00:00+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261209/p3#a261209p3
    published: 2026-12-09T02:12:21+00:00
tweet:
  author: Niantic Spatial 🌎
  handle: nianticspatial
  text: "Introducing Vega, Niantic Spatial’s real-world foundation model for physical AI. • Reconstruct metric 3D over 15× faster on one GPU • Rebuild at city scale over 500× faster: San Francisco in street-level detail in one weekend • Build visual positioning maps in seconds, with… pic.twitter.com/QMIJtTAbpN"
  url: https://x.com/nianticspatial/status/2130347171857748032
---

포켓몬고를 만든 나이언틱(Niantic)에서 갈라져 나온 나이언틱 스페이셜(Niantic Spatial)이 12월 8일, 사진·드론 영상·센서 자료를 실제 크기 그대로의 3D 지도로 바꾸는 AI 모델 '베가(Vega)'를 공개했어요. 회사는 GPU 한 장으로 3D 재구성이 15배 넘게, 도시 규모로는 500배 넘게 빨라져 샌프란시스코 거리 수준 지도를 주말 하루 만에 다시 만들었다고 밝혔어요.

**뭐가 달라졌어?**

예전엔 공장 하나를 지도로 만들려면 라이다(레이저 거리 측정기)로 몇 달을 훑고 조각을 이어 붙여야 했어요. 베가는 시중의 360도 카메라로 한 번 걸어 다니며 찍은 영상으로 몇 분 만에 재구성한다고. 지도는 말과도 이어져 있어서, 아무도 이름표를 붙이지 않은 스캔에서 "소화기"라고 검색하면 찾아 준다고 해요. 사진 한 장으로 카메라 위치를 찾는 정확도는 평균 17cm로, 날씨가 바뀌거나 몇 년 전 사진이어도 유지된다는 것.

이 회사가 겨누는 건 로봇이에요. GPS 없이 길을 찾아야 하는 배달 로봇·휴머노이드에게 진짜 세계의 지도를 주겠다는 건데요. 로봇 회사 플렉시온(Flexion)과의 시험에서 베가 자료로 학습한 주행 모델은 98% 성공해, 합성 데이터로 학습한 모델(94%)보다 나았다고 해요. 다음 장면을 그럴듯하게 지어내는 영상 기반 '월드 모델'과 달리 실제 측정에서 출발한다는 점을 강조한 것. 데이브 시트런(Dave Citron) 최고제품책임자는 "그럴 수도 있는 장면의 환각이 아니다"라고 MIT 테크놀로지 리뷰에 말했어요.

**어디까지 믿어도 돼?**

속도·정확도·시험 성공률은 모두 회사가 밝힌 수치이고, 외부 검증은 아직 없어요. 지금은 싱가포르 정부, 캘리포니아 랜초코도바시 같은 초기 고객에게 API로만 열려 있고, 1월에 더 넓게 풀 예정이에요.
