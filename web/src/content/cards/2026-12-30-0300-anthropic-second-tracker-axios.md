---
title: "앤트로픽, 올해만 두 번째 '숨은 추적' 철회…7월엔 중국 이용자 표시"
date: 2026-12-30T03:00:00+09:00
category: safety
post: 2026-12-29-1200-claude-desktop-device-check-roundup
sources:
  - name: Techmeme (Axios 헤드라인)
    url: https://www.techmeme.com/261229/p13#a261229p13
    published: 2026-12-29T16:50:01+00:00
  - name: Axios — Anthropic backlash over Claude secret tracking tool
    url: https://www.axios.com/2026/12/29/anthropic-backlash-claude-secret-tracking-tool
  - name: The Decoder — Hidden code in Claude Code secretly flagged Chinese users
    url: https://the-decoder.com/hidden-code-in-claude-code-secretly-flagged-chinese-users/
    published: 2026-07-01
  - name: CyberInsider — Anthropic removes Claude Desktop device fingerprinting
    url: https://cyberinsider.com/anthropic-removes-claude-desktop-device-fingerprinting/
    published: 2026-12-29T16:25:00+00:00
---

클로드 데스크톱의 기기 검사 모듈 '엄버 핀치(Umber Finch)'는 앤트로픽이 올해 반발에 밀려 거둬들인 두 번째 비공개 추적 장치라고 Axios가 12월 29일 짚었어요. 첫 번째는 7월에 뺀, 중국 쪽 이용자를 가려내던 코드예요. Axios는 강력한 모델을 엉뚱한 손에서 지키려는 앤트로픽의 노력이 사생활·감시 우려를 키우고 있다고 봤어요.

**7월엔 무슨 일이 있었어?**

더디코더에 따르면 2026년 4월 2일 나온 클로드 코드 2.1.91 버전부터, 프록시를 켠 이용자가 중국에 있는지, 중국 주소를 거치는지, 중국 AI 연구소와 연결돼 있는지를 몰래 확인하는 코드가 들어 있었어요. 레딧 이용자가 이를 찾아 알렸고, 소셜미디어에서 거센 반발이 일자 앤트로픽은 7월 1일 무렵 이 기능을 되돌렸어요. 앤트로픽은 당시 계정 악용과 증류(남의 모델 답을 베껴 학습하는 것)를 잡으려던 실험이라고 설명했어요.

**이번과 뭐가 닮았어?**

두 번 모두 '악용 방지'를 이유로 이용자에게 알리지 않고 넣었다가, 외부에서 발견된 뒤 뺐어요. 이번 엄버 핀치는 12월 15~27일 개인 요금제 계정 10% 미만에서 돌았고, 앤트로픽은 모은 데이터를 지우는 중이라고 CyberInsider가 전했어요. 차이는 범위예요. 7월 코드는 중국 관련 이용자를 표시하는 데 그쳤지만, 이번엔 기기 식별자와 하드웨어·VPN 정보까지 모았어요.

다만 원문(Axios)은 접속이 막혀 확인하지 못했고, Techmeme 헤드라인과 더디코더·CyberInsider 보도 기준이에요.
