---
title: "앤트로픽, 클로드 5.6부터 JSON 스키마 '보장' 뺐다"
date: 2026-12-24T06:00:00+09:00
category: agents
sources:
  - name: Claude Platform Docs — Structured outputs
    url: https://platform.claude.com/docs/en/build-with-claude/structured-outputs
  - name: Notebookcheck — Anthropic announces Claude 5.6 kills guaranteed JSON outputs and bills you when it fails
    url: https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html
    published: 2026-12-22T22:17:00+00:00
  - name: GeekNews — Anthropic, Claude 5.6부터 JSON 스키마 준수를 보장하지 않고 실패한 응답에도 과금
    url: https://news.hada.io/topic?id=39572
    published: 2026-12-23T17:37:27+00:00
---
앤트로픽(Anthropic)이 클로드 5.6 세대부터 API의 '구조화 출력(Structured Outputs)'이 지정한 JSON 형식을 반드시 지킨다는 보장을 거둬들였어요. 공식 문서에는 공지 없이 바뀌었고, 노트북체크(Notebookcheck)가 12월 22일 처음 짚었어요.

**구조화 출력이 뭐야?**

프로그램이 AI 답을 받아 바로 다음 단계로 넘기려면 답이 정해진 틀(JSON 스키마)에 딱 맞아야 해요. 이름·이메일 칸을 달라고 했는데 한 칸이라도 빠지면 다음 코드가 멈추는 것. 지금까지 앤트로픽은 모델이 글자를 내는 단계에서부터 틀을 벗어나지 못하게 막아 형식을 '보장'해 왔어요. 개발자가 직접 검사하고 다시 요청하는 수고를 덜어 주는 기능이었던 것.

**뭐가 바뀌었어?**

새 문서는 "드물게 응답이 스키마와 맞지 않을 수 있다"며, 클로드 5.5보다 나중 모델에서는 멈춤 이유(stop reason)로 그걸 알려 준다고 적었어요. 노트북체크에 따르면 이런 응답도 요청 자체는 성공으로 처리되고 `schema_enforcement_failed` 표시만 붙어요. 공식 SDK가 알아서 다시 시도하지 않아 앱이 응답마다 확인해야 하고, 형식을 못 맞춘 응답에도 요금이 붙어요(문서에도 "청구될 수 있다"고 적혀 있어요). JSON 앞에 만들었지만 돌려주지 않는 글에도 과금될 수 있어 앤트로픽이 출력 한도(max_tokens)를 두 배쯤 잡으라고 권했다고 해요. 클로드 5.5·페이블 5.2·미토스 프리뷰는 예전 보장을 그대로 유지해요.

대신 늘어난 것도 있어요. 요청 하나에 쓸 수 있는 엄격 스키마 도구가 20개에서 256개로 늘었고, 일부 복잡도 제한도 풀렸다고.

**반응은 어때?**

해커 뉴스에선 핵심 약속을 깨면서 실패에도 돈을 받는 건 실서비스에 쓸 수 없다는 비판이 많았어요. 반대로 어차피 스키마 검사와 재시도는 원래 해야 했다는 의견도 있었어요. 다만 앤트로픽은 왜 바꿨는지 설명하지 않았고, 얼마나 자주 실패하는지 숫자도 공개하지 않았어요.
