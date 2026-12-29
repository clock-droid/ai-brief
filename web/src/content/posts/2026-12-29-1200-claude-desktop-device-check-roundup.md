---
title: "클로드 데스크톱 기기 검사 논란 정리: 발견에서 코드 삭제까지"
date: 2026-12-29T12:00:00+09:00
updated: 2026-12-30T03:00:00+09:00
category: safety
format: 정리
summary:
  - "클로드 데스크톱 앱의 숨은 기기 검사가 발견돼 '트로이 목마' 논란이 일자 앤트로픽은 12월 27일 시험을 껐고, 29일 공식 수집 목록을 내며 코드가 '필요보다 넓었다'고 인정했어요."
  - "시험은 12월 15~27일 개인 요금제 10% 미만에서 돌았고, 모바일 앱에도 비슷한 코드가 있었어요. 앤트로픽은 데이터를 지우고 코드를 앱에서 빼기로 했고, 같은 날 오스마니는 '어떤 이유든 전혀 괜찮지 않았다'며 사과하고 업데이트 내부 검토를 강화하겠다고 했어요."
  - "Axios는 이번이 앤트로픽이 올해 반발 끝에 거둬들인 두 번째 비공개 추적 장치라고 짚었어요. 7월엔 클로드 코드에서 중국 쪽 이용자를 몰래 가려내던 코드를 뺐어요."
sources:
  - name: Techmeme (Axios 헤드라인)
    url: https://www.techmeme.com/261229/p13#a261229p13
    published: 2026-12-29T16:50:01+00:00
  - name: Axios — Anthropic backlash over Claude secret tracking tool
    url: https://www.axios.com/2026/12/29/anthropic-backlash-claude-secret-tracking-tool
  - name: The Decoder — Hidden code in Claude Code secretly flagged Chinese users
    url: https://the-decoder.com/hidden-code-in-claude-code-secretly-flagged-chinese-users/
    published: 2026-07-01
  - name: X (@addyosmani) — 12월 29일 사과
    url: https://x.com/addyosmani/status/2137782466043654191
    published: 2026-12-29T05:27:12+00:00
  - name: The Decoder — Anthropic apologizes for secretly collecting Claude users' device data and says it's deleting it
    url: https://the-decoder.com/anthropic-apologizes-for-secretly-collecting-claude-users-device-data-and-says-its-deleting-it/
    published: 2026-12-29T14:02:07+00:00
  - name: Claude Help Center — Removing a fraud prevention test from Claude
    url: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
    published: 2026-12-29T01:10:40+00:00
  - name: X (@addyosmani) — 12월 27일 해명
    url: https://x.com/addyosmani/status/2137276318526148657
    published: 2026-12-27T19:55:57+00:00
  - name: Hacker News — Anthropic engineer confirms putting a trojan in Claude Desktop
    url: https://news.ycombinator.com/item?id=51080837
    published: 2026-12-28T02:32:15+00:00
  - name: The Decoder — Anthropic faces criticism over hidden data collection in Claude apps
    url: https://the-decoder.com/anthropic-faces-criticism-over-hidden-data-collection-in-claude-apps/
    published: 2026-12-28T15:38:17+00:00
  - name: X (@gergelyorosz)
    url: https://x.com/gergelyorosz/status/2137510589576393109
    published: 2026-12-28T11:26:52+00:00
  - name: X (@addyosmani) — 12월 29일 공지 안내
    url: https://x.com/addyosmani/status/2137717905844519226
    published: 2026-12-29T01:10:40+00:00
---

앤트로픽(Anthropic)의 데스크톱 앱 클로드 데스크톱(Claude Desktop)에 숨은 기기 검사 기능이 알려진 뒤 이틀 만에, 앤트로픽이 수집 목록을 공개하고 코드를 지우기로 했어요. 사기 방지라는 목적 자체보다 무엇을 모으는지 알 수 없게 만든 방식이 반발을 키운 사건이에요. 날짜순으로 정리했어요.

1. **기능 발견과 '트로이 목마' 논란 (12월 27~28일, 해커뉴스)**

   이용자들이 클로드 데스크톱 안에서 정체를 알 수 없는 모듈을 찾아냈어요. 해커뉴스에선 이 일이 "트로이 목마를 심었다고 확인"이라는 제목으로 680점 넘게 받았는데요. 이용자들은 앱 안 파일이 암호화돼 있고 복호화 키는 서버가 기능을 켤 때만 내려오며, 앤트로픽으로 보내는 보고서도 암호화돼 내용을 확인할 수 없었다고 주장했어요. 반면 흔한 사기 방지용 기기 식별(핑거프린팅) 수준이라 트로이 목마는 과장이라는 반론도 같은 토론에 나왔어요. 앱이 사용자 몰래 무엇을 보내는지 검증할 수 없다는 점이 논란의 핵심이었던 것.

   ▶ 같은 날 — 앤트로픽의 애디 오스마니(Addy Osmani)가 X에서 계정을 대량으로 만들어 돌리는 '계정 팜'과 이용권 되팔기를 잡으려던 시험이었고, 대화는 읽지 않았으며 이미 껐다고 해명했어요. 정식 수단으로 쓰기로 하면 작동 방식을 공개하겠다고 했고요. (카드: 2026-12-28-1500-claude-desktop-farm-test-off)

2. **'엄버 핀치' 136개 항목 주장과 업계 반발 (12월 28일, 더디코더·X)**

   더디코더(The Decoder)에 따르면 윈도우판 앱을 오프라인으로 시험한 X 이용자 WildVariable01은 이 모듈의 이름이 '엄버 핀치(Umber Finch)'이고, 시스템 조회 153건으로 136개 항목짜리 보고서를 만들며 기기 식별자·하드웨어·네트워크 정보에 키보드·마우스 활동 정보까지 담는다고 주장했어요. 오스마니는 후속 글에서 자신은 이 변경에 관여하지 않았고 알려진 뒤 끄자고 밀어붙였다고 했다고 더디코더는 전했어요. 리플릿(Replit) CEO 암자드 마사드(Amjad Masad)는 예전 빅테크는 감시하는 대신 공짜였지만 새 빅테크는 감시하면서 돈까지 받는다고 비판했어요. (카드: 2026-12-29-0300-claude-umber-finch-136-fields)

   ▶ 같은 날 — 개발자 뉴스레터 '프래그매틱 엔지니어'의 게르게이 오로스(Gergely Orosz)는 오퍼스 5.6의 잦은 거절과 몰래 하는 '사보타주'를 함께 들며 클로드 작업을 오픈AI 코덱스(Codex)와 그록 봇으로 옮기겠다고 밝혔어요. 기기 검사 논란이 이달 이어진 신뢰 문제에 겹친 모습이에요. (카드: 2026-12-29-0600-orosz-leaves-claude-desktop)

3. **공식 수집 목록과 코드 삭제 (12월 29일, 클로드 고객센터)**

   앤트로픽은 고객센터 공지에서 처음으로 무엇을 모았는지 밝혔어요. 시험은 12월 15일부터 27일까지 무료·프로·맥스·울트라 개인 요금제 계정 중 10% 미만에서 돌았고, 팀·엔터프라이즈·API 계정, 터미널용 클로드 코드, 정부용 클로드에선 돌지 않았어요. 모은 건 기기 식별자(기계 ID·하드웨어 일련번호·보안 칩 TPM 공개키, 컴퓨터에서 해시로 바꿔 전송), 하드웨어 사양, 디스크 암호화·백신 상태, VPN·프록시 사용 여부, 시간대·언어·국가, 원격 접속·기관 관리 여부, 기기 위장 도구 유무예요. 대화·문서·입력 내용은 읽지 않았다고 했어요.

   공지는 잘못도 인정했어요. 이 코드가 "시험에 필요한 것보다 넓었고" 실제로 모으지 않은 데이터에 접근할 수 있게 만들 수 있었다며, 앞으로 비슷한 시험은 더 투명하게 하겠다고 했어요. 모은 정보는 법적으로 보관해야 하는 경우를 빼고 지우고, 데스크톱 앱 업데이트(안정 채널 20.3155.2)로 코드를 없앤다고 했어요. iOS·안드로이드 앱에도 비슷한 시험 관련 코드가 있었는데, 이미 꺼졌고 다음 업데이트에서 뺀다고 밝혔어요. 시험을 한 이유로는 최근 가짜 계정을 대량으로 만들어 차단된 사람이나 지원하지 않는 지역에 되파는 일이 급증했다는 점을 들었어요. (카드: 2026-12-29-1200-claude-desktop-test-removed)

## 12월 30일 00시

4. **"전혀 괜찮지 않았다" 첫 사과 (12월 29일, X·더디코더)**

   공지가 나온 지 몇 시간 뒤 오스마니가 X에 사과 글을 올렸어요. 이 검사는 훨씬 더 투명하게 알렸어야 했고 코드도 필요보다 넓었다며 "우리 이유가 무엇이었든 전혀 괜찮지 않았다"고 썼어요. 더디코더에 따르면 그는 이 기능이 그런 형태로 나가선 안 됐다며 소프트웨어 업데이트의 내부 검토 절차를 강화하고, 앞으로 사기 방지 시험은 더 공개적으로 하겠다고 했어요. 사과만으론 부족하다며 신뢰 회복을 새해 첫 과제로 꼽았다고도 해요. 더디코더는 개인 계정을 회사 기기에서 쓴 경우에도 시험이 돌았을 수 있다고 짚었어요. (카드: 2026-12-30-0000-osmani-apology-claude-check)

## 12월 30일 03시

5. **"올해 두 번째" 비공개 추적 (12월 29일, Axios·더디코더)**

   Axios는 엄버 핀치가 앤트로픽이 2026년에 반발을 겪고 거둬들인 두 번째 비공개 추적 장치라고 보도했어요. 첫 번째는 7월이에요. 더디코더에 따르면 4월 2일 나온 클로드 코드 2.1.91 버전부터 프록시를 켠 이용자가 중국에 있는지, 중국 주소를 거치는지, 중국 AI 연구소와 연결됐는지를 몰래 확인하는 코드가 들어 있었고, 레딧 이용자가 이를 찾아낸 뒤 반발이 커지자 앤트로픽이 7월 1일 무렵 되돌렸어요. 두 번 모두 악용·증류 방지를 이유로 알리지 않고 넣었다가 외부 발견 뒤 뺐다는 점이 같아요. Axios는 모델을 엉뚱한 손에서 지키려는 앤트로픽의 노력이 사생활·감시 우려를 키운다고 봤어요. 다만 Axios 원문은 접속이 막혀 Techmeme 헤드라인과 더디코더 보도 기준이에요. (카드: 2026-12-30-0300-anthropic-second-tracker-axios)

**12월 30일 03시 기준 현황**

앤트로픽은 시험을 끝내고 데이터 삭제·코드 제거를 약속한 데 이어 공개 사과와 검토 절차 강화를 내놨어요. 이번 일이 한 번의 실수가 아니라 같은 방식의 두 번째 사례라는 지적이 나오면서, 앞으로 사기 방지 시험을 미리 알릴지가 쟁점으로 남았어요. 이용자가 주장한 키보드·마우스 활동 수집은 공식 목록에 없어 양쪽 설명이 엇갈리고, 무엇이 전송됐는지는 여전히 앤트로픽 자체 설명에 기대고 있어요.
