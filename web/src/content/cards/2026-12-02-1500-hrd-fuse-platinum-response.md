---
title: "싱가포르대 AI, 항암제 반응 예측 F1 0.79…기존 0.34 이하"
date: 2026-12-02T15:00:00+09:00
category: medicine
sources:
  - name: GEN — AI Uses Whole-Genome Sequencing to Predict DNA Repair Defects in Tumors
    url: https://www.genengnews.com/topics/cancer/ai-uses-whole-genome-sequencing-to-predict-dna-repair-defects-in-tumors/
    published: 2026-12-01T23:33:55+00:00
  - name: Nature Genetics — Multiview learning of mutational patterns improves pancancer prediction of homologous recombination deficiency and platinum response
    url: https://www.nature.com/articles/s41588-026-02861-y
---

싱가포르국립대 암과학연구소의 제이슨 피트(Jason J. Pitt) 연구팀이 종양의 전체 유전체를 읽어 'DNA 복구 결함'을 찾아내는 AI 모델 HRD-퓨즈(HRD-Fuse)를 『네이처 제네틱스』에 발표했어요. 백금 계열 항암제가 들을지 예측하는 과제에서 F1 점수 0.79를 냈는데, 기존 예측 도구들은 0.34 미만이었다고 해요.

**DNA 복구 결함이 뭐야?**

세포는 DNA 두 가닥이 함께 끊어지면 '상동 재조합'이라는 방식으로 고치는데요. 이 기능이 고장 난 상태가 상동 재조합 결핍(HRD)이에요. BRCA1·2 유전자 변이가 대표적 원인이고, 이런 종양은 DNA를 망가뜨리는 백금 항암제에 더 잘 반응하는 경향이 있어 치료 선택에 쓰여요. 고장 난 종양은 유전체 곳곳에 독특한 '흉터'를 남기는데, 기존 도구들은 미리 고른 일부 특징만 봐서 정보를 버리기 쉬웠다는 게 연구팀 설명이에요.

**이번엔 뭐가 달라졌어?**

HRD-퓨즈는 염기 하나 바뀐 변이, 짧은 삽입·결실, 큰 구조 변이, 복제 수 변화까지 네 종류 변화를 한꺼번에 학습해 합쳐요. 여러 암 3,164건의 전체 유전체(BRCA1·2가 양쪽 모두 망가진 종양 309건 포함)로 시험한 결과, 기존 도구 CHORD·HRDetect보다 여러 과제에서 앞섰고 특히 BRCA와 흔히 연결되지 않던 암에서 차이가 컸다고 해요. 피트는 "HRD가 거의 모든 종류의 DNA 변이에 흉터를 남긴다는 건 오래 알려졌지만, 기존 도구는 그 정보를 한데 모으는 데 애를 먹었다"고 했어요.

**어디까지 믿어도 돼?**

결과는 이미 모인 유전체 자료로 검증한 것이고, 환자를 앞으로 따라가며 확인하는 전향적 검증은 현지 병원 의료진과 추진을 검토하는 단계예요. 실제 치료 결정에 쓰이려면 그 검증이 먼저 필요해요. 코드와 학습된 모델은 공개됐어요. 다만 논문 원문은 열지 못했고 GEN 보도 기준이에요.
