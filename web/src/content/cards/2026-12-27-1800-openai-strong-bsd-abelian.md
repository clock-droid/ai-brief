---
title: "OpenAI \"BSD 선행 계수 공식까지 증명\"…밀레니엄 문제 완결 주장"
date: 2026-12-27T18:00:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
sources:
  - name: OpenAI 수학 저장소 — History (December 25, 2026)
    url: https://github.com/openai/math/blob/main/history.md#december-25-2026
    published: 2026-12-25T00:00:00+00:00
  - name: OpenAI — The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields (원고)
    url: https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md
    published: 2026-12-25T00:00:00+00:00
  - name: OpenAI — The strong Birch and Swinnerton-Dyer conjecture for elliptic curves over ℚ (원고)
    url: https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/README.md
    published: 2026-12-25T00:00:00+00:00
  - name: OpenAI 수학 저장소 — Lean 형식화 범위 안내 (묶음 387)
    url: https://github.com/openai/math/blob/main/lean/docs/387.md
  - name: X (@danintheory)
    url: https://x.com/danintheory/status/2137083755848438014
  - name: OpenAI 수학 저장소 — History (December 19, 2026, 배경, 카드 2026-12-20-1200-openai-bsd-rank-conjecture)
    url: https://github.com/openai/math/blob/main/history.md#december-19-2026
    published: 2026-12-19T00:00:00+00:00
  - name: 클레이 수학연구소 — Millennium Prize Problems Update (배경)
    url: https://www.claymath.org/news/millennium-prize-problems-update-2/
    published: 2026-12-23T00:00:00+00:00
tweet:
  author: Dan Roberts
  handle: danintheory
  text: "We made a (belated) merry update to our math repo. https://t.co/OMiNSn92zu"
  url: https://x.com/danintheory/status/2137083755848438014
---

OpenAI가 12월 25일 수학 저장소에 버치–스위너턴다이어(Birch and Swinnerton-Dyer, BSD) 추측의 나머지 절반, 곧 '선행 계수 공식'까지 증명했다는 원고 8편을 올렸어요. 엿새 전 계수(rank) 부분을 낸 데 이어, 이번엔 유리수 위 모든 타원곡선은 물론 수체 위 모든 아벨 다양체로 범위를 넓혔다고 주장해요. 외부 검토 전이라 아직은 "증명했다고 주장"하는 단계예요.

**엿새 전과 뭐가 달라졌어?**

BSD 추측은 두 겹이에요. 첫째는 곡선 위 유리점을 만드는 기본 점의 개수(계수)가 L-함수가 s=1에서 0이 되는 차수와 같다는 것이고, 둘째는 그 자리에서 L-함수를 펼쳤을 때 맨 앞에 붙는 숫자(선행 계수)가 곡선의 주기·조정자(regulator)·샤–타파레비치 군의 크기 같은 산술 값들로 정확히 정해진다는 공식이에요. 12월 19일 원고는 첫째만 풀고 둘째는 "일반적으로 정하지 못했다"고 스스로 적었는데요. 이번 192쪽 원고 「유리수 위 타원곡선의 강한 BSD 추측」은 그 공식이 모든 타원곡선에서 성립한다고 주장해요. 99쪽 원고는 한발 더 나가 수체 위 모든 아벨 다양체에서 차수와 선행 계수가 BSD 예측과 같다고 해요.

방법은 '합성 산술 코호몰로지(synthetic arithmetic cohomology)'라는 새 틀을 4부작 원고로 세운 뒤, 그 안에서 정의한 '부피'를 오일러 곱과 견줘 선행 계수의 크기를 정하는 식이에요. 부호는 프로베니우스 대각합의 합이 서로 상쇄된다는 별도 추정으로 정했다고 해요. 함께 올린 원고에는 아르틴 L-함수의 정칙성에 대한 "또 다른 증명"과, 타원곡선 L-함수 값들이 서로 대수적으로 독립이라는 결과도 들어 있어요.

**어디까지 믿어도 돼?**

Lean 안내 문서에 따르면 수체 위 아벨 다양체의 강한 BSD 공식은 형식 증명과 콤퍼레이터 진술이 있어요. 다만 원고는 아벨 다양체 L-함수를 s=1 근처까지만 이어 붙였고, 전 평면으로의 확장과 함수 방정식은 "일반적으로 여전히 열려 있다"고 적었어요. 유리수 위 타원곡선은 와일스 등의 모듈러성 정리로 이 부분이 이미 해결돼 있어요. 같은 날 12월 19일 샤 군 유한성 원고의 479쪽 증명에 한 문장 수정도 올렸는데, 정리 진술은 그대로라고 했어요. 클레이 수학연구소는 23일 BSD를 '진행 중' 칸으로 옮기면서 학술지 게재와 사람의 이해를 해결 인정의 조건으로 못 박았어요. 사람 정수론자의 평가와 외부 Lean 검사 결과는 아직 나오지 않았어요.
