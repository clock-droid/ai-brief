---
title: "에포크 \"키미 K3·GLM-5.3, 글쓰기가 클로드 페이블 5 닮아\""
date: 2026-12-19T06:00:00+09:00
category: models
post: 2026-12-19-0600-epoch-distillation-summary
sources:
  - name: Epoch AI — Evidence of distillation in AI models' outputs
    url: https://epochai.substack.com/p/evidence-of-distillation-in-ai-models
    published: 2026-12-18T18:42:55+00:00
  - name: Epoch AI — Are Chinese AI models distilled from American ones? (전체 보고서)
    url: https://epoch.ai/publications/evidence-of-distillation
---

AI 연구 기관 에포크 AI(Epoch AI)가 12월 18일, AI 모델 131개의 글을 비교해 보니 중국 문샷AI의 키미 K3(Kimi K3)와 Z.ai의 GLM-5.3이 앤트로픽의 클로드 페이블 5(Claude Fable 5)와 유난히 닮았다고 발표했어요. 오픈AI·앤트로픽이 중국 회사들이 자기 모델의 답으로 몰래 학습한다고 비판해 온 '증류(distillation)' 논란에 바깥에서 숫자를 댄 셈이에요.

**증류가 뭐야?**

더 뛰어난 모델의 답을 받아 그대로 흉내 내도록 다른 모델을 학습시키는 방법이에요. 큰 모델을 처음부터 키우는 비용을 아낄 수 있어서, 회사들이 자기 큰 모델로 작은 모델을 만들 때 흔히 써요. 남의 모델로 하면 문제가 되는 것. 그런데 학습 데이터가 공개되지 않으니 밖에서 증류 여부를 알기 어려웠어요.

**어떻게 쟀어?**

과학·법률·파이썬·소설 네 종류 질문에 대한 각 모델의 답을 모은 뒤, 모델마다 그 답을 흉내 내는 작은 언어 모델을 학습시켰어요. 이 작은 모델이 다른 모델의 답도 잘 맞히면 두 모델이 닮았다고 보는 방식이에요. 오픈AI·앤트로픽·구글 딥마인드·바이트댄스 모델은 대개 자기 회사의 이전 모델과 가장 닮았어요. 반면 키미 K3는 네 분야 모두에서 페이블 5와 닮았고, 페이블 5가 나온 한 달 뒤 출시되며 능력도 함께 뛰었다고 에포크는 짚었어요. 딥시크 V4 프로는 분야마다 닮은 회사가 달랐다고.

**어디까지 믿어도 돼?**

에포크는 통계적 유사성만으로 증류를 증명할 수는 없다고 직접 못 박았어요. 키미 K3와 페이블 5 모두 전작보다 훨씬 크고 연산도 많이 썼으니 그것만으로 능력 상승 일부를 설명할 수도 있다고 덧붙였어요.
