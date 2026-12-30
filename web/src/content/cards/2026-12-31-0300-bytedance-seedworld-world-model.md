---
title: "바이트댄스 '시드월드' 공개…물리·소리까지 만드는 세계 모델"
date: 2026-12-31T03:00:00+09:00
category: models
sources:
  - name: ByteDance Seed — SeedWorld launch
    url: https://seed.bytedance.com/en/blog/world-model-seedworld-launch
    published: 2026-12-29
  - name: The Decoder — Bytedance launches SeedWorld, a "programmable world model"
    url: https://the-decoder.com/bytedance-launches-seedworld-a-programmable-world-model-for-creating-interactive-4d-worlds/
    published: 2026-12-30T14:46:24+00:00
figure:
  src: https://the-decoder.com/wp-content/uploads/2026/12/seedworld_robotic_benchmarks_realworld-scaled-1.png
  alt: "강화학습 연산을 1배, 4배, 16배, 64배로 늘릴 때 실제 로봇 과제 성공률 막대그래프. 점선은 시작 정책"
  caption: "시드월드 안에서 강화학습 연산을 늘릴수록 실제 로봇의 과제 성공률이 시작 정책(점선)보다 높아짐"
  credit: ByteDance
  url: https://the-decoder.com/bytedance-launches-seedworld-a-programmable-world-model-for-creating-interactive-4d-worlds/
  width: 2560
  height: 1604
---

바이트댄스(ByteDance) 시드(Seed) 팀이 12월 29일 '프로그래밍할 수 있는 세계 모델' 시드월드(SeedWorld)를 공개했어요. 글·그림·영상·스케치로 장면을 만들고, 그 안의 카메라·물체·사건을 마우스·키보드·음성으로 조종하는 모델이에요. 지금은 초대받은 기업 파트너만 쓰는 1.0 프리뷰예요.

**세계 모델이 뭐야?**

다음 순간 세상이 어떻게 바뀔지를 그려 내는 AI예요. 동영상 생성 모델이 정해진 영상 한 편을 만든다면, 세계 모델은 사용자가 움직일 때마다 그다음 장면을 이어서 만들어요. 구글 딥마인드(Google DeepMind)가 11월 지니 4(Genie 4)를 구독자에게 내놨고, 텐센트(Tencent)·월드랩스(World Labs)도 비슷한 모델을 냈어요.

**이번엔 뭐가 달라졌어?**

시드월드는 '언제, 어디에, 무엇을' 둘지 사용자가 정한다는 점을 내세워요. 3D 배치와 이동 경로로 여러 장면을 이어 시간에 따라 변하는 4D 공간을 만들고, 처음 동작만 주면 중력·관성·충돌은 모델이 처리해요. 시야 밖으로 나간 물체를 기억하게 했고, 주변 소리·대사·음악도 함께 만든다고. 바이트댄스는 물리 예측·소리 물리·카메라 조종·상호작용 탐색·장시간 시뮬레이션 등 공개 벤치마크 5개에서 기존 최고 기록을 모두 넘었다고 주장했어요.

로봇 실험도 했는데요. 커피 만들기 같은 과제를 시드월드 안에서 흉내 내고, 로봇 행동 모델(VLA)이 고른 행동의 결과를 시드월드가 예측하게 해 강화학습을 시켰어요. 그렇게 학습한 정책을 실제 로봇에 올렸더니 시작 정책보다 성공률이 높았고, 연산을 1배에서 64배로 늘릴수록 꾸준히 올랐다고 해요.

**어디까지 믿어도 돼?**

모두 바이트댄스 자체 시연과 측정이에요. 해상도·길이·기억 시간 같은 사양과 벤치마크 이름별 점수는 글에 나오지 않았고, 공식 글도 앞으로 정확도를 높이고 반응 지연을 줄이겠다고 적었어요. 접근은 피드백을 보며 넓힐 예정이고 대기 명단을 받고 있어요.
