---
title: "라쉬카 \"오픈 모델, 공개 때 폐쇄형보다 2~6개월 뒤\""
date: 2026-12-04T09:00:00+09:00
category: models
sources:
  - name: Sebastian Raschka — How Far Behind Are Open-Weight Models?
    url: https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html
    published: 2026-12-03
figure:
  src: https://sebastianraschka.com/images/blog/2026/how-far-behind-are-open-weight-models/open-weight-model-lag.webp
  alt: "2024년 5월부터 2026년 12월까지 폐쇄형 최고 점수를 계단선으로, 오픈 웨이트 모델 공개 시점을 점으로 표시하고 각 모델의 격차 일수를 적은 그래프와 12월 3일 기준 격차 표"
  caption: "폐쇄형 최고 점수(계단선)와 오픈 모델 공개 시점(점). 12월 3일 기준 키미 K3.1 프로는 93일, 아마존 에르고는 177일 뒤처짐"
  credit: Sebastian Raschka
  url: https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html
  width: 1410
  height: 1748
---

가중치를 공개한 대표 오픈 웨이트 모델들은 공개 시점에 폐쇄형 모델보다 대략 2~6개월 뒤처져 있었다고 머신러닝 연구자 세바스찬 라쉬카(Sebastian Raschka)가 12월 3일 블로그에서 집계했어요.

**어떻게 쟀어?**

오픈 웨이트 모델은 누구나 내려받아 돌릴 수 있게 가중치(학습된 숫자)를 푼 모델이에요. 라쉬카는 평가 항목이 버전마다 바뀌는 지능 지수 대신, 시간에 따라 견줄 수 있게 만든 아티피셜 애널리시스(Artificial Analysis)의 '진척 지수 v1'을 썼어요. 오픈 모델이 가중치를 푼 날과, 일반에 공개된 폐쇄형 모델이 같은 점수에 처음 닿은 날 사이의 날수를 격차로 셌어요.

**지금은 얼마나 벌어져 있어?**

12월 3일 기준 폐쇄형 선두는 클로드 페이블 5.2(368점), 오픈 웨이트 선두는 중국 문샷의 키미 K3.1 프로(337점)예요. 클로드 페이블 5.1이 같은 점수에 닿은 건 93일 전이라 약 3개월 차이인데요. 키미가 가중치를 푼 11월 4일엔 64일이었으니, 그사이 폐쇄형이 더 나아간 것. 미국 오픈 웨이트 선두인 아마존 에르고(323점)는 177일, 약 6개월 뒤라 중국과 미국 오픈 모델 선두끼리도 3개월쯤 벌어져 있어요. 공개 시점 격차는 라마 3.1 405B 71일, 딥시크-R1 130일, 키미 K3 95일, 에르고 175일로, 꾸준히 줄거나 느는 흐름은 보이지 않아요.

**어디까지 믿어도 돼?**

지수 하나에 기댄 측정이고, 폐쇄형은 공개된 모델만 셌어요. 라쉬카도 연구소들이 아직 내놓지 않은 내부 모델로는 이 점수에 더 일찍 닿았을 수 있다고 적었어요.
