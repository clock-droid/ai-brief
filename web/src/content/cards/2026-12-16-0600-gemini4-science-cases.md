---
title: "딥마인드 \"제미나이 4로 시뮬레이터 9종 최대 54% 빨라져\"…과학 사례 공개"
date: 2026-12-16T06:00:00+09:00
category: science
post: 2026-12-16-0300-google-ai-in-science-summary
sources:
  - name: Google DeepMind — How Gemini 4 is helping scientists accelerate their research
    url: https://deepmind.google/blog/how-gemini-4-is-helping-scientists-accelerate-their-research/
    published: 2026-12-15T17:53:30+00:00
figure:
  src: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-4-accelerating-science-bl.width-1600.format-webp_u05V90X.webp
  alt: "오픈소스 시뮬레이션 소프트웨어 9종의 시간 절감률 가로 막대그래프. APBS 평균 54%·최대 86%, xtb 평균 44%·최대 96%, AutoDock Vina 평균 29%·최대 92%, GROMACS 평균 5%·최대 30%"
  caption: "제미나이가 만든 패치로 줄어든 시뮬레이터 실행 시간. 진한 막대는 평균, 옅은 막대는 한 작업에서의 최대치"
  credit: Google DeepMind
  url: https://deepmind.google/blog/how-gemini-4-is-helping-scientists-accelerate-their-research/
  width: 1600
  height: 900
---

구글 딥마인드(Google DeepMind)가 12월 15일 과학자들이 에이전트 개발 도구 안티그래비티(Antigravity)에서 제미나이 4(Gemini 4)로 낸 연구 사례를 묶어 공개했어요. 같은 날 나온 '과학자 AI 사용 100만 건 분석'이 넓은 통계였다면, 이번 글은 구체적인 결과물이에요. 구글은 형식 증명, 원 프로젝트에 합쳐진 코드, 벤치마크, 실험실 검증으로 결과를 뒷받침했다고 강조했어요.

**가장 눈에 띄는 숫자는?**

과학계가 공용으로 쓰는 오픈소스 시뮬레이션 프로그램을 빠르게 만든 일이에요. 인용이 가장 많은 10종 중 9종을 손봤고, 관리자들과 함께 CP2K·LAMMPS·GROMACS·기후 모델 CESM 등 8개 계열에 63건의 코드 수정이 실제로 합쳐졌어요. 대표 작업 기준으로 실행 시간이 평균으로는 최대 54%, 한 작업에선 최대 96% 줄었다고. 이런 프로그램은 해마다 3만7천 편 넘는 논문에 인용되고 슈퍼컴퓨터 CPU 수백억 코어시간을 쓰는데, 대개 작은 연구자 팀이 본업 틈틈이 수십 년째 관리해 속도를 다듬을 여유가 없었어요. 구글은 수정이 모두 합쳐져 쓰이면 중간 규모 국가 슈퍼컴퓨터 하나가 1년 내내 도는 만큼의 연구 용량이 생긴다고 추산했어요. 예컨대 양자화학 프로그램 xTB 작업이 평균 44% 빨라져, 2주 걸리던 분자 형태 탐색이 1주 남짓으로 준다고.

**다른 사례는?**

스탠퍼드 물리학자 패트릭 헤이든(Patrick Hayden)은 제미나이와 함께 3차원에서도 '수동 양자 메모리'가 수학적으로 가능함을 보였고, 증명을 Lean 4로 형식 검증했어요. 수동 양자 메모리는 하드디스크의 자석처럼 계속 오류를 고치지 않아도 스스로 정보를 지키는 저장 방식인데요. 1990년대 이후 4차원에선 가능하고 우리 공간인 3차원에선 증명되지 않았던 문제예요. 그 밖에 단백질 구조 예측 대회 CASP17 문제와 효소 개량 사례도 실었어요.

무료 이용 시범에는 신청이 약 5만 건 몰렸고, 100여 개 나라 1,800여 기관의 연구자 1만 명 이상이 들어왔다고 해요. 다만 양자 메모리 결과는 동료 심사 전 사전 공개 논문이고, 속도 향상 수치는 딥마인드가 직접 잰 것이라 하드웨어·컴파일러·작업에 따라 달라진다고 구글도 밝혔어요.
