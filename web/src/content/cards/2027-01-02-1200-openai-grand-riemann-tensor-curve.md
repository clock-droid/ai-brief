---
title: "OpenAI \"대리만 가설 증명\" 39편·1만 9천 쪽…MIT 검사 88개 통과"
date: 2027-01-02T12:00:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
sources:
  - name: OpenAI 수학 저장소 — History (December 31, 2026)
    url: https://github.com/openai/math/blob/main/history.md
    published: 2026-12-31T00:00:00+00:00
  - name: MIT 앤드루 서덜랜드 — The arithmetic tensor curve (Lean 검사 기록)
    url: https://math.mit.edu/~drew/arithmetic-tensor-curve/
    published: 2027-01-01T00:00:00+00:00
  - name: OpenAI 수학 저장소 — Lean 형식화 범위 안내 (묶음 389)
    url: https://github.com/openai/math/blob/main/lean/docs/389.md
  - name: OpenAI 수학 저장소 — README
    url: https://github.com/openai/math
  - name: AI타임스 — 오픈AI, '리만 가설 확장판' 증명 주장...MIT 교수 기계 검증 통과
    url: https://www.aitimes.com/news/articleView.html?idxno=219109
    published: 2027-01-02T00:17:15+00:00
  - name: Julie Shields — welp (정수론 대학원생 블로그)
    url: https://juliptic.github.io/posts/2026/12/welp/
    published: 2026-12-31T00:00:00+00:00
  - name: 워털루대 마이클 루빈스타인 — Alpöge/Claude proof of the Generalized Riemann Hypothesis (배경)
    url: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
  - name: Scientific American — Was Math's Grand Unified Theory Just Solved by AI? (배경)
    url: https://www.scientificamerican.com/article/was-maths-grand-unified-theory-just-solved-by-ai/
    published: 2026-12-29T00:00:00+00:00
---

OpenAI가 12월 31일 수학 저장소에 원고 55편을 한꺼번에 올렸어요. 그중 39편이 '산술 텐서 곡선(arithmetic tensor curve)'이라는 새 틀로 대리만 가설(Grand Riemann Hypothesis)과 수체 위 GLₙ 랭글랜즈 상호성을 증명했다는 연작이에요. 이튿날 MIT 수학자가 Lean 증명을 바깥에서 돌려 검사 88개가 모두 통과했다고 기록했지만, 사람의 검토는 아직이라 "증명했다고 주장"하는 단계예요.

**대리만 가설이 뭐야?**

리만 가설은 제타 함수가 0이 되는 자리가 모두 한 직선(실수부 1/2) 위에 있다는 추측이에요. 소수가 얼마나 고르게 퍼져 있는지가 이 자리에 달려 있어요. 대리만 가설은 같은 주장을 제타 함수의 '친척'인 L-함수 전체로 넓힌 거예요. 11월엔 앤트로픽의 레벤트 알푀게(Levent Alpöge)가 클로드와 함께 일반화 리만 가설을 Lean으로 증명했다고 발표했고, 12월 29일엔 익명 계정이 GLₙ 랭글랜즈 상호성과 대리만 가설을 Lean으로 증명했다고 주장했어요. 이번 OpenAI 원고는 같은 산을 또 다른 길로 오른 셈이에요.

**무엇을 올렸고, 무엇이 검사됐어?**

저장소 기록에 따르면 연작의 7번 원고가 대리만 가설과 일반화 라마누잔 추측, 8번이 수체 위 일반선형군의 랭글랜즈 상호성·함자성을 다뤄요. AI타임스는 39편 분량을 1만 9,125쪽으로 전했어요. 같은 날 강제항 없는 3차원 나비에–스토크스 방정식의 해가 유한 시간에 폭발한다는 원고 5편과, 진공에서 약한·강한 우주 검열 가설이 모두 깨진다는 원고 6편도 함께 올라왔어요.

MIT의 앤드루 서덜랜드(Andrew Sutherland)는 1월 1일 네트워크를 끊은 기계 두 대로 53,886개 모듈을 빌드하고, 대리만 가설·강한 아르틴 추측·블로흐–가토 등 11개 명제마다 검사기 8종을 돌려 "88개 검사 모두 통과"라고 적었어요. 증명이 기본 공리 세 개 말고 다른 가정을 쓰지 않았는지, 증명된 문장이 미리 정한 문제 파일과 같은지를 본 거예요.

**어디까지 믿어도 돼?**

서덜랜드 스스로 Lean 문장이 원고와 기존 난제를 정확히 옮겼는지는 "이 페이지가 다루지 않는 별개의 질문"이라고 선을 그었어요. OpenAI도 원고를 "다듬은 논문이 아니라 가공 전 연구 데이터"로 보라며, 저장소 전체에서 Lean으로 형식화된 주요 결과는 약 42%라고 밝혔어요. 연작엔 "일부 결과는 다른 곳에서도 증명됐고 우선권을 주장하지 않는다"는 문구도 붙었어요. 같은 날 보형 표현을 연구하는 정수론 대학원생 줄리 실즈(Julie Shields)는 블로그에 학위논문에서 보이려던 결과가 이번 출력의 따름정리일 것 같다며 "검증은 됐지만 증명은 안 된" 결과로 다루는 관행이 생길 거라고 썼어요.
