---
title: "中 AI 연구소 6곳 모델에 블랙웰 흔적… 텐센트·알리바바 추가"
date: 2026-12-14T12:00:00+09:00
category: policy
post: 2026-12-14-1200-checkpoint-forensics-2-summary
sources:
  - name: Unemployment Labs (Will DePue) — Checkpoint Forensics 2
    url: https://unemploymentlabs.com/checkpoint-forensics-2
    published: 2026-12-12T21:36:25+00:00
  - name: X (@willdepue)
    url: https://x.com/willdepue/status/2131865785115246998
    published: 2026-12-12T21:36:25+00:00
  - name: X (@gavinsbaker) — 반응
    url: https://x.com/gavinsbaker/status/2132194415288660478
    published: 2026-12-13T19:22:17+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261213/p21#a261213p21
tweet:
  author: will depue
  handle: willdepue
  text: "We now have direct evidence of Blackwell GPUs in mainland China. Following Andrew Gritsevskiy’s work, we recovered logs showing Blackwell-class chips across eight Chinese organizations — from Alibaba clusters in Ulanqab (40) and Shanghai (8) to Peking University. The weight… pic.twitter.com/b1H1fxm92h"
  url: https://x.com/willdepue/status/2131865785115246998
---

중국 수출이 막힌 엔비디아 블랙웰(Blackwell) GPU의 흔적이 텐센트와 알리바바의 새 모델에서도 나왔다고, 윌 드퓨(Will DePue)의 언에임플로이먼트 랩스(Unemployment Labs)가 12일 두 번째 보고서에서 주장했어요. 11월 딥시크·문샷·미니맥스·앤트그룹에 이어 흔적이 나온 중국 연구소가 6곳이 됐다는 것. 다만 칩을 어떻게 손에 넣었는지, 수출 통제를 어겼는지는 기록이 보여 주지 않는다고 보고서 스스로 밝혔어요.

**모델 가중치에 칩 '지문'이 어떻게 남아?**

모델은 학습 전에 난수로 채운 초기 가중치에서 출발해요. 보고서에 따르면 파이토치(PyTorch)의 엔비디아 경로에서는 칩의 연산 묶음(SM) 수가 난수를 늘어놓는 간격을 정해요. SM이 148개인 B200·B300과 152개인 GB200·GB300은 같은 시드라도 숫자가 다른 자리에 놓이는 것. 텐센트 Hy4-flash는 임베딩 표의 마지막 512줄 가운데 119줄이 152-SM 배치로 다시 만든 값과 비트 하나까지 같았고, 알리바바 Qwen4-35B-A3B도 따로 시험한 세 구간에서 모두 152-SM 배치가 가장 잘 맞았어요. 두 회사의 앞 모델은 구세대 호퍼(Hopper)로 읽혔다고 해요.

**알리바바 로그에는 지역 이름까지**

알리바바의 공개 성능 로그에 나온 블랙웰 GPU 식별자 90개 중 48개가 울란차브(40개)와 상하이(8개)를 가리키는 서버 이름 옆에 있었다고 해요. 프로파일러 파일 201개에서는 같은 칩이 한 칸에선 중국용 L20, 다른 칸에선 B300으로 찍혔고, 'NVIDIA L20D'라는 이름 4개는 'NVIDIA B300 SXM6 AC'와 정확히 같은 길이가 되도록 공백이 붙어 있었다고. 보고서는 이런 기록으로 중국 쪽이 쓸 수 있는 블랙웰을 약 12만 6,000개, 그중 본토에 2만 7,000~4만 개로 추정했어요.

**어디까지 믿어도 돼?**

보고서는 서버 이름이 현장 확인이 아니고, 초기 가중치를 만든 칩이 곧 학습한 칩이라는 건 추론이며, 수량은 가정을 깐 시나리오 중앙값이라고 적었어요. 투자자 개빈 베이커(Gavin Baker)는 X에서 이 작업을 높이 평가하면서도, 엔비디아가 판 블랙웰 약 1,000만 개에 견주면 밀반입분은 0.27% 수준이라고 짚었어요.
