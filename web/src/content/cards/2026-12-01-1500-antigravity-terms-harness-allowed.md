---
title: "구글 안티그래비티 약관 수정, 다른 하네스서 호출 허용"
date: 2026-12-01T15:00:00+09:00
category: agents
sources:
  - name: X (@_mohansolo)
    url: https://x.com/_mohansolo/status/2127598572006744189
    published: 2026-12-01T03:00:00+00:00
  - name: Google Antigravity — Additional Terms
    url: https://antigravity.google/terms?hl=en
tweet:
  author: Varun Mohan
  handle: _mohansolo
  text: "Hey all, we heard your feedback that our previous Antigravity Terms of Service caused some confusion, so we’ve updated them to be more clear about what’s acceptable use, including allowing developers to call the AGY harness from other harnesses. More important"
  url: https://x.com/_mohansolo/status/2127598572006744189
---

구글이 코딩 에이전트 도구 안티그래비티(Antigravity)의 약관을 고쳐, 다른 에이전트 도구에서 안티그래비티를 불러 쓰는 것을 명시적으로 허용했어요. 구글 딥마인드의 바룬 모한(Varun Mohan)이 12월 1일 X에서 "이전 약관이 혼란을 줬다는 피드백을 들었다"며 수정 사실을 알렸고, 데미스 허사비스(Demis Hassabis) CEO가 이 글을 리트윗했어요.

예전 약관 6절은 외부 도구로 안티그래비티에 접근하는 것을 위반으로 보고, 계정 정지 사유가 될 수 있다고 적었는데요. 이 때문에 개발자 포럼에는 "내 도구에서 안티그래비티 CLI를 불러도 되느냐"는 질문이 줄을 이었고, 11월 말에는 안티그래비티를 쓰다 구글 계정이 막혔다는 글까지 퍼졌어요(모한은 그 건이 안티그래비티와 무관했다고 해명). 지금 공개된 약관은 손대지 않은 하네스(harness, 모델에 도구·작업 환경을 붙여 에이전트로 돌리는 실행 틀)를 '다른 하네스의 도구나 하위 에이전트로 부르는 것', CLI를 화면 없는 헤드리스 모드로 쓰는 것, 남이 만든 화면으로 감싸는 것을 허용 사례로 들어요.

선은 여전히 있어요. 안티그래비티가 발급한 OAuth 토큰 같은 자격 증명을 공식 실행 환경 밖에서 쓰는 것, 하네스를 외부 에이전트의 '날것 모델 창구(raw model proxy)'로 바꿔 쓰는 것은 금지예요. 대신 위반 시 제재 범위는 좁혔어요. 정지 대상은 안티그래비티 이용 권한이고, 재활성화를 요청할 이의 절차가 있으며, "구글 계정 전체에는 영향이 없다"고 적었어요. 다만 공개된 약관 페이지에 수정 날짜는 표시돼 있지 않고, 모한의 글 뒷부분은 잘려 있어 이번에 함께 바뀐 다른 내용이 더 있는지는 확인하지 못했어요.
