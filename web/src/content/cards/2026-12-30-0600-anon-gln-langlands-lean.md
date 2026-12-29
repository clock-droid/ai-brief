---
title: "익명 1,800만 줄 Lean 코드, 'GLₙ 랭글랜즈 상호성' 증명했다고 주장"
date: 2026-12-30T06:00:00+09:00
category: science
post: 2026-12-30-0600-langlands-gln-explainer
sources:
  - name: Scientific American — Was Math's Grand Unified Theory Just Solved by AI?
    url: https://www.scientificamerican.com/article/was-maths-grand-unified-theory-just-solved-by-ai/
    published: 2026-12-29T00:00:00+00:00
  - name: The Decoder — Someone may have proved part of the "grand unified theory of mathematics" with AI
    url: https://the-decoder.com/someone-may-have-proved-part-of-the-grand-unified-theory-of-mathematics-with-ai/
    published: 2026-12-29T19:06:07+00:00
  - name: GeekNews — 수체 위 GLₙ의 랭글랜즈 상호성과 대 리만 가설을 다룬 익명의 Lean 코드
    url: https://news.hada.io/topic?id=39959
    published: 2026-12-29T18:36:24+00:00
  - name: Wikipedia — Langlands program (배경)
    url: https://en.wikipedia.org/wiki/Langlands_program
  - name: Azimuth (존 바에즈) — Post-Millennium Problem 1 (배경)
    url: https://johncarlosbaez.wordpress.com/2026/12/25/post-millennium-problem-1/
    published: 2026-12-25T00:00:00+00:00
---

성탄절 무렵 깃허브에 이름 없는 계정이 약 1,800만 줄, 100GB 가까운 Lean 코드를 올려 '수학의 대통일 이론'이라 불리는 랭글랜즈 프로그램의 큰 조각을 증명했다고 주장했어요. 수체 위 모든 일반선형군(GLₙ)에서 랭글랜즈 상호성이 성립한다는 내용이에요. 다만 작성자도, 검증 결과도 아직 확인되지 않았어요.

**무엇을 증명했다는 거야?**

랭글랜즈 프로그램은 정수 방정식의 해를 다루는 정수론의 대상마다, 전혀 다른 분야인 '보형 형식'(아주 대칭적인 함수) 쪽에 짝이 있다는 추측 묶음이에요. 1966~67년 로버트 랭글랜즈(Robert Langlands)가 내놨는데요. 1995년 앤드루 와일스(Andrew Wiles)가 페르마의 마지막 정리를 증명한 것도 이 그물의 한 가닥(GL₂의 일부)을 푼 것이었어요. 저장소 README는 날짜를 "12/25/66–12/25/26"으로 적어 60주년을 기념했고, GeekNews가 정리한 목록에 따르면 같은 범위의 라마누잔·셀베르그 추측, 대 리만 가설, 아벨 다양체의 퐁텐–마주르 추측까지 다룬다고 해요. 사이언티픽 아메리칸이 인용한 칠레 가톨릭대 엑토르 파스텐(Hector Pasten)은 "사람들이 아주 먼 미래의 일로 여기던 것"이라고 했어요.

나흘 전 수리물리학자 존 바에즈(John Baez)가 '포스트 밀레니엄 문제' 첫 번째로 바로 이 '랭글랜즈 상호성 + 대 리만 가설'을 내걸었다는 점도 눈에 띄어요.

**누가, 어디까지 확인했어?**

MIT의 앤드루 서덜랜드(Andrew Sutherland)가 AI를 써서 독립 검사를 진행하고 있고, 보도 시점까지 오류는 찾지 못했지만 검사는 끝나지 않았어요. 작성자로는 11월 리만 가설 증명을 주장한 앤트로픽의 레벤트 알푀게(Levent Alpöge)가 거론돼요. 디코더에 따르면 Lean 파일 주석에 "알푀게–익명–클로드의 2026년 11월 '만물의 정수론'"이라는 문구가 있지만, 이것이 저자라는 증거는 아니에요. 알푀게나 앤트로픽의 입장은 나오지 않았어요. 바에즈가 내건 기준처럼 사람이 이해하고 심사한 논문이 나오기 전까지는 수학계가 '해결'로 치지 않을 가능성이 커요.
