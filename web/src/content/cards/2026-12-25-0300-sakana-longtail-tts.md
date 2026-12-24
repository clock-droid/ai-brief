---
title: "사카나 AI 일본어 TTS 공개…안 들어 본 한자어 정답률 50→92%"
date: 2026-12-25T03:00:00+09:00
category: models
sources:
  - name: Sakana AI — 日本語TTS 研究ブログ (longtail-tts)
    url: https://pub.sakana.ai/j-tts/
    published: 2026-12-23T23:15:00+00:00
  - name: X (@SakanaAILabs)
    url: https://x.com/SakanaAILabs/status/2135876859233714330
  - name: arXiv — 2611.37197
    url: https://arxiv.org/abs/2611.37197
  - name: 허깅페이스 — SakanaAI/longtail-tts
    url: https://huggingface.co/SakanaAI/longtail-tts
tweet:
  author: Sakana AI
  handle: SakanaAILabs
  text: "Sakana AI は、書き言葉の読みに強い日本語音声合成（TTS）モデルの重みと、話し言葉での出現頻度別に読みの正確さを評価するベンチマーク「SpeechFreq-Yomi」を公開しました。\n\nブログ：https://t.co/6oaxUUXLRk"
  url: https://x.com/SakanaAILabs/status/2135876859233714330
---

일본 사카나 AI(Sakana AI)가 12월 24일, 글에서만 나오는 어려운 한자어를 잘 읽는 일본어 음성합성(TTS) 모델의 가중치와 평가 벤치마크 '스피치프리크-요미(SpeechFreq-Yomi)'를 공개했어요. 학습한 대화 녹취에 한 번도 안 나온 단어의 읽기 정답률이 50%에서 92%로 올랐다고.

음성합성 모델은 말소리로 읽는 법을 배우지만 실제로 읽어 주는 건 글이에요. 사카나가 일본어 팟캐스트 녹취 약 24만7,000시간을 세어 보니 글에 쓰이는 한자어 약 23만 종의 51.1%가 한 번도 등장하지 않았어요. 예컨대 '時'와 '雨'를 따로 읽을 줄 알아도 '時雨'를 '시구레'로 읽는 건 알 수 없는 것. 그래서 후리가나(읽기)를 지정할 수 있는 교사 모델이 기본 모델이 틀리는 단어를 읽게 해 약 13만9,000시간 합성 음성을 만들고, 이걸로 큐원3-TTS(17억 파라미터)를 다시 학습했어요.

상용 한자 읽기 벤치마크에선 95.6%로 제미나이 3.8 플래시 TTS(94.0%)·일레븐랩스(91.3%)보다 높았다고 해요. 다만 회사 자체 벤치마크가 중심이고, 자연스러움은 충분히 평가하지 않았으며 읽기 오류가 모두 고쳐진 건 아니라고 연구진이 밝혔어요.
