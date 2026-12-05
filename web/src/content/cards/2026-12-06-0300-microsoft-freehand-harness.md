---
title: "MS 'FreeHand', 공식 하네스보다 점수 5.1↑·비용 49%↓"
date: 2026-12-06T03:00:00+09:00
category: agents
sources:
  - name: Microsoft Research — Freehand 프로젝트 페이지
    url: https://microsoft.github.io/FreeHand/
    published: 2026-12-05T16:32:51+00:00
  - name: GitHub — microsoft/FreeHand
    url: https://github.com/microsoft/FreeHand
  - name: GeekNews — FreeHand 소개
    url: https://news.hada.io/topic?id=38425
    published: 2026-12-05T16:32:51+00:00
figure:
  src: https://microsoft.github.io/FreeHand/case-pdf.png
  alt: "78쪽 PDF 분석 과제에서 OpenCode는 PDF 전체를 문맥에 넣어 입력 토큰이 260K까지 늘고, Freehand는 텍스트로 바꿔 grep으로 필요한 줄만 읽어 73K 안팎에 머무는 그래프"
  caption: "같은 재무제표 과제에서 OpenCode는 13.09달러, Freehand는 2.66달러로 같은 점수"
  credit: Microsoft Research 외
  url: https://microsoft.github.io/FreeHand/
  width: 2400
  height: 602
---

AI 에이전트를 감싸는 프로그램(하네스)은 지시를 적게 할수록 더 잘한다는 결과가 나왔어요. 마이크로소프트 리서치(Microsoft Research)와 시안교통대·저장대·푸단대 연구진이 공개한 '프리핸드(Freehand)'는 5개 분야, 3개 최상위 모델 계열의 11개 평가 설정 모두에서 각 모델 회사가 만든 공식 하네스(Codex, Claude Code, Gemini CLI)보다 평균 5.1점 높고 비용은 49% 낮았다고 해요.

**하네스가 뭐야?**

모델이 파일을 읽고 명령을 실행하게 해 주는 작업 환경이에요. 지금 흔한 하네스는 긴 지시문, 20개 넘는 도구, 일정 길이가 차면 대화를 자동으로 요약하는 장치를 미리 깔아 두는데요. 프리핸드는 실행 환경만 설명한 200단어쯤의 지시문, bash 명령창 하나, 모델이 직접 고치는 대화 기록 파일만 줘요. 기다릴 시간도 모델이 명령마다 정하게 한 것.

**차이는 어디서 났어?**

사례가 구체적이에요. 78쪽 재무 공시 분석에서 OpenCode는 PDF 전체를 문맥에 넣고 매번 다시 보내 13.09달러를 썼지만, 프리핸드는 PDF를 텍스트로 바꾼 뒤 필요한 줄만 찾아 2.66달러로 같은 점수를 냈어요. 기차표 예매 화면 조작에서는 Codex가 430번 호출에 57.45달러를 쓰고 실패했는데 프리핸드는 9.95달러로 성공했다고.

다만 Terminal-Bench 4에서 하위 등급 모델은 오히려 공식 하네스가 5.1~6.7점 앞섰어요. 연구진도 최상위 모델에서만 프리핸드가 앞섰다고 구분해 밝혔어요. 사례 비교는 한 번씩 돌린 결과이고, 일부 모델·하네스는 벤치마크 하나에서만 견줬어요.
