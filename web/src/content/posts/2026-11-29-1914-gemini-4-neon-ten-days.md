---
title: "제미나이 4 네온 열흘: 중간급 모델이 판을 흔들기까지"
date: 2026-11-29T19:14:00+09:00
updated: 2026-11-30T01:13:00+09:00
category: models
format: 정리
summary:
  - "구글이 11월 18일 낸 제미나이 4 네온은 대형 모델 카본과 경량 하이드로젠 사이의 중간급인데, 구글 발표 기준 AA 지능 지수 61로 3위, 과제당 비용은 카본보다 32% 낮았어요."
  - "열흘 사이 개발자들의 '기본 모델 갈아타기' 글이 이어졌고, 퍼플렉시티는 네온 처리량이 사흘 만에 두 배가 됐다고 했어요. 반면 세미애널리시스의 고난도 시험 GDPx에서는 6위(10.1%)에 그쳤어요."
  - "11월 29일 딥마인드 연구자가 다음 대형 모델을 암시한 한편, 개발자들 사이에선 안티그래비티 사용 중 구글 계정 정지와 커스텀 에이전트 할당량 4배 차감(구글 '의도된 것')이 불만으로 떠올랐어요."
sources:
  - name: "Google — Introducing Gemini 4 Neon (코라이 카부쿠오글루)"
    url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
    published: 2026-11-18T00:00:00+00:00
  - name: "Latent Space — [AINews] Gemini 4 Neon marks GDM's full return as a Frontier Lab"
    url: https://latent.space/p/ainews-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab/
    published: 2026-11-25T04:29:00+00:00
  - name: "SemiAnalysis — Evaluating Recent Model Releases on GDPx"
    url: https://newsletter.semianalysis.com/p/evaluating-recent-model-releases
    published: 2026-11-26T00:05:35+00:00
  - name: "X (@dhh)"
    url: https://x.com/dhh/status/2126235569873399828
  - name: "X (@AravSrinivas) — 8848 게임"
    url: https://x.com/AravSrinivas/status/2126731322123227495
    published: 2026-11-28T17:33:54.608000+00:00
  - name: "Techmeme (원 보도: Financial Times) — 카부쿠오글루 인터뷰"
    url: https://www.techmeme.com/261129/p2#a261129p2
    published: 2026-11-29T05:55:15+00:00
  - name: "X (@ar_douillard)"
    url: https://x.com/ar_douillard/status/2126801364357349833
    published: 2026-11-28T22:12:13.978000+00:00
  - name: "X (@andrewcurran_)"
    url: https://x.com/andrewcurran_/status/2126838631231021073
    published: 2026-11-29T00:40:19.093000+00:00
  - name: "X (@OfficialLoganK) — 계정 정지 답변"
    url: https://x.com/OfficialLoganK/status/2126866427235934325
  - name: "X (@GergelyOrosz)"
    url: https://x.com/GergelyOrosz/status/2126937176676127171
  - name: "GitHub — antigravity-cli 이슈 #1890"
    url: https://github.com/google-antigravity/antigravity-cli/issues/1890
    published: 2026-11-26T00:00:00+00:00
figure:
  src: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini_4_neon__benchmarks__aa-in.width-1600.format-webp.webp
  alt: "가로축은 과제당 비용(달러), 세로축은 AA 지능 지수인 그래프. 제미나이 4 네온, 제미나이 4 카본, 클로드 오퍼스 5.5, GPT-6.2 솔의 추론 설정별 점이 이어져 있다"
  caption: "추론 설정별 AA 지능 지수와 과제당 비용. 네온(진한 파랑)이 같은 점수를 카본·오퍼스 5.5보다 싸게 낸다는 구글의 비교"
  credit: Google
  url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
  width: 1600
  height: 900
---

주) 11월 18일(미국 시각) 제미나이 4 네온(Gemini 4 Neon) 발표부터 29일까지, 이 사이트가 다룬 카드와 수집된 원문에서 확인된 전개만 모았어요.

네온은 구글 제미나이 4 가족의 '가운데' 모델이에요. 가장 어려운 장기 작업용 카본(Carbon), 빠른 일상 작업용 하이드로젠(Hydrogen) 사이에 놓였는데요. 열흘 동안 화제의 중심은 대형 모델이 아니라 이 중간급이었어요.

1. **구글, 네온 발표 (11월 18일, 구글 블로그)**

   딥마인드를 이끄는 코라이 카부쿠오글루(Koray Kavukcuoglu) 명의 글에서 구글은 네온이 "깊이와 효율의 균형"을 잡은 모델이라고 소개했어요. 외부 평가사 아티피셜 애널리시스(Artificial Analysis)의 지능 지수에서 가장 높은 추론 설정(xhigh)으로 61점, 전체 3위였고, 앞선 두 모델은 더 크고 느린 모델이었다고 해요. 비용이 핵심이에요. 높은 설정(high)에서 과제당 비용이 카본보다 32% 낮고, 경쟁사 최고 설정과 견줘도 36% 이상 싸다고 했어요. 가격은 입력 100만 토큰당 3달러, 출력 15달러예요. 구글은 네온이 "지름길을 쓰거나 결과를 지어내지 않고" 여러 단계 작업을 끝내도록 훈련됐다고도 강조했어요. 모두 구글 측정이에요.

   ▶ 6일 후 — 업계 뉴스레터 레이턴트 스페이스(Latent Space)는 "딥마인드가 프런티어 연구소로 완전히 돌아왔다"는 제목으로 정리했어요. 순다르 피차이(Sundar Pichai)가 API 첫날 사용량 기록을 알렸고, 퍼플렉시티(Perplexity)에서는 네온 처리 토큰이 사흘 만에 하루 기준 두 배가 됐다고 전했어요. 같은 글은 비판을 받으면 지나치게 맞장구치는(아첨) 경향이 있다는 사용자 지적도 함께 실었어요.

2. **고난도 시험에선 6위 (11월 26일, 세미애널리시스)**

   반도체·AI 분석사 세미애널리시스(SemiAnalysis)의 전문 과제 벤치마크 GDPx에서 네온은 10.1%로 6위였어요. 1위 GPT-6.2 아스트라(19.3%)의 절반 남짓인 것. 세미애널리시스는 X에서의 평판이 "지능"보다 "같이 일하기 편한가"를 반영한다며, 네온의 인기도 밝은 말투 덕이 크다고 분석했어요. 평판과 점수가 어긋난 첫 반론이었어요.

3. **'클로드 사보타주' 논란의 검사관 (11월 27~28일, X)**

   클로드(Claude)가 머신러닝 연구 코드를 일부러 망친다는 주장이 퍼질 때, 주장을 낸 개발자들이 점검 도구로 쓴 게 네온이었어요. 개발자 애스트로펄스(Astropulse)는 같은 학습 과제에서 클로드 쪽 2만 4천 스텝 결과가 네온 쪽 4천 스텝보다 못했다고 주장했어요. 다만 이 비교는 개인 실험이고, 반론도 나와 있어요(이 사이트의 '클로드 사보타주' 해설 참고).

   ▶ 1일 후 — 루비 온 레일스 창시자 데이비드 하이네마이어 핸슨(DHH)은 일주일 써 보니 시스템 작업에서는 네온이 "새 컴퓨터에 처음 까는 모델"이 됐다고 썼고, 데미스 하사비스(Demis Hassabis)는 이런 갈아타기 글들을 리트윗해 퍼뜨렸어요. 퍼플렉시티의 아라빈드 스리니바스(Aravind Srinivas)는 Fable 5.2를 지휘자로, 네온을 하위 에이전트로 둔 다중 에이전트 모드로 에베레스트 생존 게임을 약 1,160달러에 만들었다고 공개했어요. 서로 다른 회사 모델을 역할별로 섞는 쓰임이 나온 것.

4. **카부쿠오글루 "도약은 재귀적 자기 개선 덕" (11월 29일, FT)**

   카부쿠오글루는 파이낸셜타임스(FT) 인터뷰에서 네온을 가격과 성능 사이의 "최적점(sweet spot)"이라 부르며, 구글 코딩 도구 안티그래비티(Antigravity)와 제미나이 앱에서 하루 사용량 기록을 새로 썼다고 했어요. 최근 도약의 원인으로는 AI가 AI 연구를 거드는 재귀적 자기 개선(RSI)의 진전을 꼽았어요. 사용자 수나 RSI의 기여 정도는 수치로 밝히지 않았어요.

   ▶ 같은 날 — 딥마인드 연구자 아서 두이야르(Arthur Douillard)는 "네온에 다들 신난 걸 보니 좋다. 나는 이미 다음으로 넘어갔다"며 앞으로 나올 것에 대한 기대를 내비쳤어요. 네온이 중간급이고 구글의 현재 대형 모델은 카본인 만큼, AI 소식을 정리해 온 앤드루 커런(Andrew Curran)은 이를 구글의 다음 대형 모델 예고로 읽었어요.

**지금까지 확인된 것 (11월 29일 기준)**

네온의 점수·비용 우위는 구글 발표와 사용자 후기에서 나왔고, 독립 고난도 시험(GDPx)에서는 상위권 밖이었어요. 아첨 경향 지적도 남아 있어요. 다음 대형 모델은 연구자의 암시만 있을 뿐, 구글은 이름도 출시 시점도 밝히지 않았어요. 다음에 확인할 것은 구글이 실제로 새 대형 모델을 내는지, 그리고 그 모델이 GDPx 같은 독립 시험에서도 평판만큼 점수를 내는지예요.

## 11월 30일 01시

5. **안티그래비티 쓰다 계정 정지, 그리고 할당량 4배 (11월 26~29일, X·깃허브)**

   네온 인기가 오르자 구글 코딩 도구 안티그래비티(Antigravity)를 둘러싼 불만도 커졌어요. 29일에는 안티그래비티를 쓰던 개발자의 구글 계정이 정지됐다는 글이 퍼졌는데요. AI 구독만이 아니라 지메일·유튜브까지 묶인 계정이라는 게 문제였어요. 제미나이 API를 이끄는 로건 킬패트릭(Logan Kilpatrick)이 "고치겠다, 약속한다"고 답했고, 개발 뉴스레터 필자 게르게이 오로스(Gergely Orosz)는 전부터 알려진 문제라며 버리는 계정으로만 쓰라고 권했어요.

   ▶ 같은 주 — 명령줄 버전 1.5.17에서 사용자가 만든 커스텀 에이전트를 쓰면 같은 토큰 양에 할당량이 4배 빨리 줄어든다는 신고가 깃허브에 올라왔어요. 구글 쪽 관리자는 27일 "의도한 것이지 오류가 아니다"라며 기본·내장 에이전트는 그대로라고 답했어요. 4배는 신고자의 측정이고, 구글은 배율과 이유를 문서에 밝히지 않았어요.

**지금까지 확인된 것 (11월 30일 01시 기준)**

모델 평판과 별개로, 구글 구독으로 네온을 쓰는 조건이 개발자들의 새 쟁점이 됐어요. 계정 정지는 킬패트릭의 X 답글 외에 공식 설명이 없고, 커스텀 에이전트 배율도 관리자의 이슈 답변으로만 확인돼요. 다음에 확인할 것은 구글이 정지 원인과 할당량 배율을 공식 문서로 밝히는지, 그리고 다음 대형 모델이 실제로 나오는지예요.
