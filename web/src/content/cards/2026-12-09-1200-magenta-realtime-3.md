---
title: "구글 '마젠타 리얼타임 3', 연주 들으며 0.32초 앞서 반주"
date: 2026-12-09T12:00:00+09:00
category: media
post: 2026-12-09-1200-magenta-realtime-3-summary
sources:
  - name: "Magenta — Magenta RealTime 3: A Full-Duplex Live Accompaniment Model"
    url: https://magenta.tensorflow.org/magenta-realtime-3
    published: 2026-12-08T16:54:38+00:00
  - name: X (@GoogleMagenta)
    url: https://x.com/GoogleMagenta/status/2130345319649219027
  - name: Magenta — MRT3 소개 페이지
    url: https://magenta.tensorflow.org/mrt3
tweet:
  author: Magenta
  handle: GoogleMagenta
  text: "Today we’re launching Magenta RealTime 3 (MRT3): a live accompaniment model that responds dynamically to your playing. It follows your harmony and rhythm, or can lead you into entirely new musical territory Get it on our blog, HF or Github: https://t.co/TmDjNSlDpp https://t.co/J2tmWSyxdh"
  url: https://x.com/GoogleMagenta/status/2130345319649219027
---

구글의 음악 AI 팀 마젠타(Magenta)가 12월 8일, 사람이 연주하는 소리를 실시간으로 들으며 함께 반주하는 오픈 웨이트 모델 '마젠타 리얼타임 3(MRT3)'을 공개했어요. 노트북에서 인터넷 없이 돌아가고, 기타를 치거나 허밍만 해도 화성과 리듬을 따라 베이스·드럼 같은 파트를 붙여 줘요.

**예전엔 뭐가 달랐어?**

이전 버전(MRT2)은 글이나 MIDI 신호로 스타일을 정해 주면 음악을 만들어 내는 방식이었어요. MRT3은 들어오는 소리 자체를 조종 신호로 써요. 듣는 동시에 연주하는 '전이중(full-duplex)' 오디오-투-오디오 모델이라는 것. 입력을 녹음하고 압축했다가 다시 소리로 바꾸는 데 시간이 걸려 그냥 만들면 늘 반 박자 늦게 되는데요. MRT3은 320밀리초(0.32초) 앞을 내다보고 소리를 만들어, 박자 맞추는 클릭 없이도 연주와 박이 맞게 했어요.

**안에서 박자를 세고 있었다**

팀이 모델 내부를 뜯어본 결과도 흥미로워요. 3,072차원짜리 내부 표현 안에 박자에 맞춰 원을 그리며 도는 2차원 '시계'가 두 개 있었는데, 하나는 상대 연주를, 다른 하나는 자기 연주를 따라갔어요. 두 시계가 거의 직교해서 서로 섞이지 않는다고. 다음 단어(소리) 예측만 배운 모델이 사람처럼 자기와 상대의 박을 따로 센다는 관찰이에요.

다만 M2 맥스·M3 프로 이상 맥에서만 돌아가고, 곡 전체 구조를 미리 정해 두는 기능은 아직 없어 팀도 다음 과제로 꼽았어요.
