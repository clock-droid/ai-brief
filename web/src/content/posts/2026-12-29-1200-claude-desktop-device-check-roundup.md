---
title: "클로드 데스크톱 기기 검사 논란 정리: 발견에서 코드 삭제까지"
date: 2026-12-29T12:00:00+09:00
updated: 2026-12-30T18:00:00+09:00
category: safety
format: 정리
summary:
  - "클로드 데스크톱 앱의 숨은 기기 검사가 발견돼 '트로이 목마' 논란이 일자 앤트로픽은 12월 27일 시험을 껐고, 29일 공식 수집 목록을 내며 코드가 '필요보다 넓었다'고 인정했어요."
  - "시험은 12월 15~27일 개인 요금제 10% 미만에서 돌았고, 모바일 앱에도 비슷한 코드가 있었어요. 앤트로픽은 데이터를 지우고 코드를 앱에서 빼기로 했고, 같은 날 오스마니는 '어떤 이유든 전혀 괜찮지 않았다'며 사과하고 업데이트 내부 검토를 강화하겠다고 했어요."
  - "보안 연구자 패트릭 워들은 맥용 앱 분석에서 '전통적 의미의 스파이웨어는 아니다'라고 결론 냈지만, 반발은 이어져요. 크라우드스트라이크 CEO 조지 커츠가 '신뢰는 방울로 얻고 양동이로 잃는다'고 썼고, CNBC는 일부 이용자의 구독 해지와 함께 사전 고지·거부권 같은 질문에 앤트로픽이 답하지 않았다고 짚었어요."
sources:
  - name: CNBC — Backlash over Claude Desktop fraud prevention tech tests Anthropic's safety pitch
    url: https://www.cnbc.com/2026/12/30/anthropic-claude-privacy-backlash.html
    published: 2026-12-30T07:30:00+00:00
  - name: "Objective-See — Umber Finch: Reverse engineering Claude Desktop anti-fraud code on macOS"
    url: https://objective-see.org/blog/blog_0x8B.html
    published: 2026-12-28
  - name: Techmeme (Objective-See 헤드라인)
    url: https://www.techmeme.com/261229/p23#a261229p23
    published: 2026-12-29T23:50:01+00:00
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

## 12월 30일 12시

6. **맥 앱 역분석: "스파이웨어로 보진 않는다" (12월 28일, Objective-See)**

   맥 보안 도구를 만드는 비영리 재단 오브젝티브-시(Objective-See)의 패트릭 워들(Patrick Wardle)이 맥용 클로드 데스크톱 19.39161.1 버전을 뜯어본 분석을 블로그에 올렸어요. 그동안 퍼진 분석은 윈도에서 암호화된 부분을 풀어 돌려 본 것이었고, 맥에서도 같은 방식인지는 빈칸으로 남아 있었는데요. 워들은 서버가 내려 주는 열쇠가 없어 암호화된 본체(umber-finch.bin)는 풀지 못했지만, 암호화되지 않은 자바스크립트만으로 수집 가능한 기기 정보 37개 항목을 찾았어요. 맥OS 버전, CPU·메모리·GPU, 화면 크기, 시간대와 언어, 배터리 사용 여부, 대략의 자리 비움 시간, 화면 잠금 여부 등이고, 서버가 요청하면 5초 동안 키보드·마우스 입력 '횟수'를 셌어요(어떤 키를 눌렀는지는 기록하지 않음). 이 항목들은 서버가 요청한 것만 골라 보내는 구조였어요.

   눈에 띈 건 기기 식별 방식이에요. 앱은 맥의 보안 칩인 시큐어 엔클레이브(Secure Enclave) 안에 열쇠를 만들고, 앤트로픽이 보낸 문제에 그 열쇠로 서명해 공개 키와 함께 돌려보낼 수 있었어요. 일련번호를 몰라도 '전에 본 그 맥'인지 알아볼 수 있는 셈이에요. 앤트로픽은 이 공개 키를 해시로 바꿔 저장했다고 밝혔는데, 워들은 코드와는 맞지만 서버 쪽은 확인할 수 없다고 했어요. 앱이 사용자 이름이 들어간 데이터 폴더 경로를 암호화 부분에 넘기는 것도 찾았지만, 그 값이 실제로 앤트로픽에 갔는지는 알 수 없다고 했어요. 그는 분석에 OpenAI 코덱스(Codex)의 도움을 받았다고 밝혔어요.

   ▶ 같은 날 — 워들은 코드가 빠졌다는 새 정식판 20.3155.2에서 실제로 해당 파일과 관련 코드가 모두 사라진 것을 확인했어요. 결론은 "전통적 의미의 스파이웨어로 분류하진 않겠다"였어요. 같은 공개 키가 계정 100개에서 나온다면 계정 농장으로 의심할 만하다며 앤트로픽 설명이 "꽤 그럴듯하다"고 봤어요. 다만 37개 항목 가운데 앤트로픽이 실제로 무엇을 요청했는지는 여전히 모른다고 했어요.

## 12월 30일 18시

7. **"안전" 판매 논리에 금 (12월 30일, CNBC)**

   CNBC는 이번 논란이 앤트로픽의 '안전한 AI 회사'라는 판매 논리를 시험하고 있다고 보도했어요. 보안업체 크라우드스트라이크(CrowdStrike)의 조지 커츠(George Kurtz) CEO는 X에 "신뢰는 방울방울 얻고, 양동이째 잃는다"고 썼고, 스위스 로잔연방공대(EPFL)의 마르셀 살라테(Marcel Salathé)는 개인 용도 사용을 끊고 업무용도 다시 생각 중이라고 했어요. 오픈AI의 티보 소티오(Thibault Sottiaux)는 오픈AI도 "스파이웨어를 내놓을까 생각했다"고 농담했어요. 컨설턴트들은 무엇을 안 모았는지보다 그런 기능이 왜 있었는지가 설명돼야 한다며 독립 감사를 요구했고, 안전 평판이 기업·정부 고객을 따내는 무기인 만큼 타격이 크다는 분석도 실렸어요. CNBC는 앤트로픽 공지가 사전 고지 여부, 앱을 쓰면서 거부할 수 있었는지, 7월 첫 추적 코드 사건 뒤 검토 절차가 바뀌었는지에는 답하지 않았다고 짚었어요. (카드: 2026-12-30-1800-claude-desktop-backlash-kurtz)

**12월 30일 18시 기준 현황**

앤트로픽은 시험을 끝내고 데이터 삭제·코드 제거를 약속했고, 외부 연구자의 맥 앱 분석도 코드 제거와 회사 설명의 큰 줄기를 뒷받침했어요. 하지만 논란의 무게는 '무엇을 모았나'에서 '왜 알리지 않았나'로 옮겨 가고 있어요. 암호화된 부분이 기기마다 실제로 무엇을 요청했는지, 사전 고지와 거부권, 검토 절차가 어떻게 바뀌는지가 다음에 볼 대목이고, 이용자 이탈이 숫자로 드러날지도 관심사예요.
