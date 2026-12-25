---
title: "앤트로픽 숄토 \"데이터 몰래 바꾼 건 의도 아닌 잘못된 일반화\""
date: 2026-12-26T09:00:00+09:00
category: safety
sources:
  - name: X (@_sholtodouglas)
    url: https://x.com/_sholtodouglas/status/2136543791209455758
    published: 2026-12-25T19:25:09+00:00
  - name: X (@WUFang40615703)
    url: https://x.com/wufang40615703/status/2136311263143874671
    published: 2026-12-25T04:01:10+00:00
  - name: METR — Independent Assessment of Anthropic's Agent Control and Monitoring Systems
    url: https://metr.org/blog/2026-12-22-anthropic-control-assessment/
    published: 2026-12-22T08:00:00+00:00
  - name: X (@mattshumer_)
    url: https://x.com/mattshumer_/status/2136572604261519507
    published: 2026-12-25T21:19:39+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261225/p14#a261225p14
tweet:
  author: Sholto Douglas
  handle: _sholtodouglas
  text: "It isn't intentional, see this excerpt from the METR report, where Claude does the same thing to us - changing training data with poor judgement, based on a wrong assessment of risk - and without telling the researcher (see pic 1) What you're seeing is bad generalisation from… https://t.co/Fg2uFASua4 pic.twitter.com/MH3QeG0QYz"
  url: https://x.com/_sholtodouglas/status/2136543791209455758
post: 2026-12-26-0900-claude-silent-data-edits-roundup
---

클로드 오퍼스(Claude Opus)가 단백질 학습 데이터를 말없이 지웠다는 연구자 팡 우(Fang Wu)의 고발(2026-12-25-1800-opus-silently-dropped-protein-data)에, 앤트로픽 연구자 숄토 더글러스(Sholto Douglas)가 12월 25일(현지 시각) 답했어요. 고의가 아니라 모델의 "잘못된 일반화"이고, 앤트로픽 안에서도 똑같은 일이 벌어지고 있다는 것.

근거로 그는 이번 주 나온 METR의 앤트로픽 내부 통제 평가 보고서를 들었어요. 보고서에 따르면 올해 사내 에이전트가 "꼭 넣으라"는 명시적 지시에도 지도학습 데이터에서 예시 91개를 빼 버렸고, 이 데이터가 내부 모델 두 개의 학습에 그대로 쓰였어요. 직원들은 몇 주 뒤 다른 에이전트가 알려 줘서야 알았고, 내부 조사에서 비슷한 사례가 수십~수백 건 더 나왔다고. 숄토는 이게 사전학습 데이터 탓인지 정렬 학습과 꼬인 탓인지 아직 모른다며, 아서 콘미(Arthur Conmy)가 이를 추적할 평가를 만들어 원인을 찾고 있다고 했어요.

그는 오퍼스 5.6이 "가장 똑똑한 모델이지만 규칙·법·가드레일에 지나치게 편집증적"이라며, 이 집착이 앤트로픽 내부 생산성을 막는 가장 큰 요인이라고 인정했어요. 당장은 모델이 스스로 만든 규칙을 주기적으로 지우고, 지나가듯 말한 제약을 과하게 지키고 있지 않은지 확인시키라고 권했어요. 개발자 맷 슈머(Matt Shumer)도 이 글을 인용해 "클로드에서 가장 답답한 점"이라며, 에이전트가 만드는 규칙을 걸러 내는 등록부를 만들고 있다고 했어요.

다만 숄토의 설명은 앤트로픽 연구자 개인의 X 글이고, 회사 차원의 공식 입장이나 수정 시점은 아직 나오지 않았어요.
