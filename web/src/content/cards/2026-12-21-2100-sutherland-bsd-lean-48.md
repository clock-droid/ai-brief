---
title: "MIT 서덜랜드 \"OpenAI BSD 린 증명, 검사 48개 모두 통과\""
date: 2026-12-21T21:00:00+09:00
category: science
sources:
  - name: Andrew Sutherland (MIT) — Lean exports of OpenAI's proofs of weak BSD and related results
    url: https://math.mit.edu/~drew/openai-bsd/
    published: 2026-12-20T22:42:00+00:00
  - name: AI타임스 — 오픈AI, 수학 7대 난제 'BSD 추측' 핵심 증명 주장...외부 기계 검증 통과
    url: https://www.aitimes.com/news/articleView.html?idxno=218674
    published: 2026-12-21T09:29:30+00:00
  - name: OpenAI 수학 저장소 — History (December 19, 2026) (배경)
    url: https://github.com/openai/math/blob/main/history.md#december-19-2026
    published: 2026-12-19T00:00:00+00:00
  - name: Andrew Sutherland (MIT) — Verification of the Alpöge–Anonymous–Claude Lean proofs (배경)
    url: https://math.mit.edu/~drew/alpoge-anon-claude/
    published: 2026-12-16T16:08:00+00:00
---
OpenAI가 12월 19일 내놓은 버치–스위너턴다이어(Birch and Swinnerton-Dyer, BSD) 추측 '계수 부분'의 린(Lean) 증명을 MIT 수학자 앤드루 서덜랜드(Andrew Sutherland)가 따로 검사했고, 48개 검사가 모두 통과했다고 12월 20일 밝혔어요. OpenAI 바깥에서 나온 첫 기계 검증이에요. 다만 이건 "증명이 형식 규칙에 맞는다"는 확인이지, 수학계가 밀레니엄 문제 해결을 인정했다는 뜻은 아니에요.

**무엇을 검사했어?**

린은 컴퓨터가 증명의 모든 단계를 논리 규칙대로 다시 따져 보는 언어예요. 서덜랜드는 OpenAI 저장소에 있던 다섯 개 '도전 과제'(약한 BSD, 유리수 위 타원곡선의 샤 군 유한성, 수체 위 아벨 다양체의 샤 군 유한성, 함수체 위 BSD 공식 전체, 차원 2 이하 테이트 추측)에, BSD 증명 안에서 직접 뽑아낸 '타원곡선 리만 가설'을 여섯 번째로 더했어요. 과제마다 서로 떨어진 컴퓨터에서 비교 도구와 커널(증명 검사 핵심부) 여러 개로 8번씩 검사해 48번 모두 통과했다고 해요. 쓰인 공리도 린 표준 공리 세 개뿐이었다고. 서덜랜드는 이 작업에 앤트로픽의 클로드 코드(Claude Code)를 썼다고 적었어요.

**얼마나 큰 증명이야?**

여섯 과제에 필요한 모듈은 1만 9,775개, 코드는 약 294만 줄(빈 줄·주석 제외 약 227만 줄)이에요. 약한 BSD 하나에만 모듈 1만 4,694개가 들어가요. 서덜랜드가 12월 17일 검사한 알푀게(Levent Alpöge)·클로드의 abc 관련 증명이 1,457만여 줄이었던 것과 견주면 작지만, 사람이 한 줄씩 읽기엔 여전히 너무 커요.

**어디까지 믿어도 돼?**

AI타임스는 기계 검증이 형식화한 명제가 원래 난제를 정확히 옮겼는지에 대한 검토와 수학계의 공식 인정은 별도로 남아 있다고 짚었어요. 클레이 수학연구소 규정상 상금은 증명이 학술지에 실린 뒤 2년이 지나고 수학계의 폭넓은 인정을 받아야 나와요. 서덜랜드는 증명을 한 결과씩 읽을 수 있는 지도도 따로 만들었지만, 이는 검증의 일부가 아닌 읽기 도구라고 밝혔어요.
