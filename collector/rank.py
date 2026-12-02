"""후보 순위표.

data/inbox의 후보 중 발표 48시간 이내이고 아직 글로 쓰지 않은 것을 같은 사건끼리 묶고,
중요도 점수를 매겨 상위 N개를 짧은 표로 낸다. 글쓰기 작업은 이 표를 위에서부터 검토한다 (WRITING.md 1절).

점수 구성 (높을수록 먼저 검토):
- 신선도: 6시간 이내 3, 12시간 2, 24시간 1, 48시간 0
- 출처 등급(sources.json tier): 1차 원천 3, 전문 매체 2, 국내 2차·대량 집계 0. X 원문은 2
- Techmeme이 트윗 자체를 기사로 올렸으면(발표 트윗) +2
- 특갤 화제: X 링크가 특갤 글에 올라왔으면 2, 그 글의 추천 10/20/40 이상이면 +1/+2/+3, 조회 3000 이상 +1
- 같은 사건을 다룬 출처 수: 출처 하나 늘 때마다 +1 (최대 +3)
- 이미 쓴 사건(collector/coverage.py)은 상위 60자리에 넣지 않고 아래 '이미 쓴 사건의 새 출처' 칸에 따로 모은다
- AI 순위: 범위가 넓은 매체(sources.json broad)의 글과 기사에 붙은 반응 트윗이 AI·기술과 무관하면 순위표에서 뺀다 (머리줄에 뺀 수를 적는다)
- 핵심 인물(연구소 경영진·수석 과학자·튜링/필즈상 수상자 등)의 발언 +2
- 혁신성: 새 모델·논문·벤치마크·증명·발견·로봇 시연·오픈소스 공개 +2 / 인수·투자 유치·주가·소송·인사·정치 공방 -1
- 급상승 지표: GitHub 오늘 별 500/1000 이상 +1/+2, 허깅페이스 급상승 점수 100/300 이상 +1/+2
- 인기 팟캐스트 차트(애플 기술·비즈니스 분야) 25위/100위 안 +2/+1. 유튜브 조회 2만/10만 이상 +1/+2
- 사용자 관심: 직접 지정(collector/interests.json), 내용 유사도(주인의 반응·읽은 기록이 붙은 글과 닮은 정도),
  출처·분류별 반응률로 -4~+4. 내용 유사도와 반응률을 얼마나 쓸지는 매 실행 과거 반응으로 되짚어 자동으로 고른다
  (collector/preferences.py, 계산은 collector/taste.py, 자동 조정은 collector/tune.py)
- 인터뷰·강연 몫: 영상·팟캐스트끼리 신선도·출처 등급을 빼고 겨룬 상위 5개는 순위가 낮아도 보인다 (속보에 밀리지 않게)
- 출연자 유명도(영상·팟캐스트): 제목에 나온 생존 인물의 위키백과 30일 조회 1만/3만/30만 이상 +1/+2/+3. 핵심 인물 점수와 겹치면 큰 쪽만 (collector/fame.py)
- 넓은 매체에서 AI·기술이 제목에 있으면(주제이면) +1
- 탐색 후보: 관심 점수를 뺀 점수 상위 40 안에서 아직 반응이 없는 영역이거나 취향 점수가 음수인 것 3개를 맨 위에 따로 보인다

경제 섹션 후보(sources.json에서 경제 분류 출처의 글)는 AI와 따로 겨뤄 같은 파일 아래쪽 "경제 순위"에 상위 30개로 낸다.
경제 점수는 economy_score() 설명 참고 (AI의 혁신·AI 관문 점수를 쓰지 않는다).

사용: python3 collector/rank.py [--top 60] [--econ-top 30]
이미 검토하고 건너뛴 후보(data/skipped.jsonl)와 이미 글의 출처로 실린 후보는 빠진다.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import re
from pathlib import Path

import coverage
import fame
import preferences
import paywall_queue as pq
import techmeme as tm
import transcript_queue as tq

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CONTENT = ROOT / "web" / "src" / "content"
OUT = DATA / "shortlist.md"
WINDOW_H = 48
# 경제 섹션 분류 (web/src/categories.ts ECON_CATEGORIES와 같아야 한다)
ECON_CATEGORIES = {"rates", "markets", "companies", "commodities", "trade", "investors"}
# 경제 쪽 핵심 인물: 이름난 투자자·중앙은행 수장·재무장관 (2026-11-28, research/06-econ-sources.md의 출처 인물)
ECON_PEOPLE = re.compile(
    r"\b(buffett|munger|howard marks|dalio|druckenmiller|ackman|tepper|klarman|einhorn|grantham|damodaran|asness|"
    r"icahn|soros|cathie wood|dimon|powell|lagarde|ueda|bailey|bessent|yellen|summers|el-erian|pettis|setser|tooze)\b"
    r"|버핏|하워드 막스|달리오|드러켄밀러|애크먼|파월|라가르드|우에다|베선트|이창용", re.I)
FAME = fame.load_cache()
# 출연자 위키 30일 조회수 → 점수. 2026-11-28 실측(팟캐스트 차트·영상 제목에서 찾은 생존 인물 65명):
# 중앙값 1만 안팎, 상위 20% 3만 안팎, 누구나 아는 이름(정치인·빅테크 CEO) 30만 이상
FAME_PTS = [(300_000, 3), (30_000, 2), (10_000, 1)]
TALK_N = 5  # 인터뷰·강연 몫: 뉴스와 따로 겨뤄 매번 검토하는 영상·팟캐스트 수
VIDEO_WINDOW_H = 96  # 인터뷰·팟캐스트 (영상·음성 모두 퍼지는 데 며칠 걸린다)

STOP = set("""the and for with from that this into over after about what will says said new how why are was has have its
their your more than just only also amid via per using use used can not but you all one two now our out who which when
https http com www status""".split())
# broad 매체(Nature·Cell·바이오 전문지 등)에서 AI·기술 글만 골라내는 관문 (우주 기술은 AI 없이도 통과). 바이오 글은 AI가 섞인 것만 통과한다 (2026-11-28 사용자 결정).
# 학술지 제목은 "AI" 대신 방법 이름을 쓰므로 AI 바이오 표현을 함께 본다. 생물 용어와 겹치는 낱말은 좁힌다:
# neural circuit·neural barcode, quantum dot, ChIP-seq는 AI·기술 소식이 아니다.
AI_TECH = re.compile(
    r"\b(ai|a\.i\.|llm|gpt|claude|gemini|agent|robot|algorithm|semiconductor|compute|data ?center|automation|software"
    r"|artificial intelligence|machine[- ]learn\w*|deep[- ]learn\w*|neural[- ]?(?:network|net)s?|neural (?:interface|implant|decod\w*|prosthe\w*)s?|foundation models?|language models?"
    r"|generative|diffusion models?|alphafold\w*|isomorphic labs|de novo (?:\w+ )?design\w*|virtual (?:cell|scientist)s?"
    r"|self-driving lab\w*|lab autonomy|autonomous (?:lab|laborator)\w*"
    # BCI(장수·BCI·양자 분야): 학술지 제목은 'BCI' 대신 전극·임플란트·신경보철로 쓴다.
    r"|bcis?|brain[-– ](?:computer|machine)|brain implants?|neuroprosthe\w*|neurotechnolog\w*"
    r"|(?:intracortical|implanted|implantable|microelectrode|utah) (?:\w+ )?(?:electrodes?|arrays?|devices?|implants?)"
    r"|neuralink|synchron|paradromics|precision neuroscience|blackrock neurotech"
    # 우주(에너지·우주 분야): 관문은 넓게 통과시키고, AI나 경제와 이어지는지는 글쓰기 단계가 가린다 (WRITING.md 2절 "AI 밖 기술 분야").
    # 'orbital'은 분자 궤도(molecular orbital)와 겹쳐 우주 쪽 짝말이 붙을 때만 본다.
    r"|spacex|starship|starlink|blue origin|rockets?|launch vehicles?|satellites?(?! (?:cells?|dna|glia))|space ?stations?|spacecraft|spaceflight"
    r"|space (?:industry|economy|tourism|mining|exploration|race|force|agency|startup|company|companies|data ?cent\w*|solar)"
    r"|orbital (?:data ?cent\w*|compute|launch\w*|rocket\w*|station\w*|economy)|in orbit|low earth orbit|leo constellation"
    r"|lunar|moon (?:landing|base|mission)s?|mars (?:mission|landing|colony|base)s?|nasa|artemis|astronauts?|asteroid mining"
    # 칩·컴퓨트: 회사 기사 제목엔 'chip'이 없다 (WSJ 엔비디아 기사 3편이 -4로 빠짐, 2026-11-28).
    r"|nvidia|tsmc|asml|sk hynix|hbm\d?\w*|gpus?|tpus?|amd|intel|broadcom|qualcomm|foundr(?:y|ies)|wafers?|lithograph\w*"
    # 자율주행·드론(로봇·자율주행 분야)
    r"|waymo|robotaxis?|cybercabs?|self-driving|driverless|autonomous (?:vehicle|car|truck|driving)s?|full self-driving|zoox|wayve|pony\.ai"
    r"|drones?(?! bees?)|evtols?"
    r"|chip(?!-?seq)|quantum(?! dots?))\b"
    r"|인공지능|에이전트|로봇|반도체|자동화|양자|뇌[-– ]?컴퓨터|뇌 임플란트|뉴럴링크|우주|위성|발사체|스페이스X|스타십|누리호|엔비디아|하이닉스|로보택시|자율주행|드론", re.I)
INNOVATION = re.compile(
    r"\b(launch(es|ed)?|release[sd]?|unveil\w*|introduc(es|ed|ing)|open[- ]?sourc\w*|open[- ]weights?|new model|"
    r"benchmark\w*|state[- ]of[- ]the[- ]art|sota|breakthrough|proof|proves?|proved|theorem|discover\w*|arxiv|"
    r"humanoid|outperform\w*|surpass\w*)\b"
    r"|공개|출시|증명|돌파|발견|벤치마크|신모델|오픈소스|시연|최초", re.I)
BUSINESS = re.compile(
    r"\b(acquir\w*|acquisition|raise[sd]?|raising|funding|valuation|ipo|stock|shares|lawsuit|sue[sd]?|suing|ceo|board|"
    r"investor\w*|merger|antitrust|probe|tariff\w*|lobby\w*|earnings|revenue|layoff\w*|scandal|resign\w*)\b"
    r"|인수|투자 유치|상장|주가|시총|소송|이사회|제소|실적|매출|정치", re.I)
KEY_PEOPLE = re.compile(
    r"\b(hinton|lecun|bengio|hassabis|sutskever|altman|amodei|jensen huang|suleyman|musk|karpathy|noam brown|pachocki|"
    r"terence tao|fei-fei li|eisman|borcherds|schmidt|gundotra|tegmark|nadella|pichai|zuckerberg|alexandr wang|mark chen|"
    r"jan leike|chris olah|paul christiano|ilya)\b|힌튼|르쿤|벤지오|하사비스|알트만|아모데이|젠슨|머스크|카파시", re.I)
# 자막을 받아 둘 영상의 발언자: AI 쪽 핵심 인물 + 경제 쪽 핵심 인물 (transcript_queue.is_target, mac_transcripts.py)
SPEAKERS = re.compile(f"(?:{KEY_PEOPLE.pattern})|(?:{ECON_PEOPLE.pattern})", re.I)
TRENDING_SOURCES = {"github-trending", "hf-trending-models"}
PLACEHOLDER = re.compile(r"^(pic\.twitter\.com/\S+|https?://t\.co/\S+)$")


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def load_candidates() -> list[dict]:
    rows = []
    for f in sorted(glob.glob(str(DATA / "inbox" / "*.jsonl"))):
        for line in open(f, encoding="utf-8"):
            if line.strip():
                rows.append(json.loads(line))
    return rows


def written_urls() -> set[str]:
    urls = set()
    for p in glob.glob(str(CONTENT / "*" / "*.md")):
        urls |= {u.strip('"').rstrip("/") for u in re.findall(r"url: (\S+)", Path(p).read_text(encoding="utf-8"))}
    return urls


def skipped_urls() -> set[str]:
    """글쓰기 작업이 이미 검토하고 건너뛴 후보 (data/skipped.jsonl). 순위표에서 뺀다."""
    path = DATA / "skipped.jsonl"
    if not path.exists():
        return set()
    return {json.loads(l)["url"].rstrip("/") for l in path.read_text(encoding="utf-8").splitlines() if l.strip()}


def age_hours(r: dict) -> float:
    t = r.get("published") or r["collected"]
    return (now() - dt.datetime.fromisoformat(t)).total_seconds() / 3600


def display_title(r: dict) -> str:
    title = r["title"].strip()
    if (not title or PLACEHOLDER.match(title)) and r.get("signal"):
        return f"[특갤] {r['signal']['title']}"
    if ctx := r.get("context"):
        who = (r.get("tweet") or {}).get("author") or ""
        return f"{ctx['title']}  ← X {who}: {title[:60]}"
    return title


def tokens(r: dict) -> set[str]:
    tw = r.get("tweet") or {}
    # 트윗은 작성자 이름도 넣는다 — 같은 발언을 다룬 기사("Alexandr Wang says …")와 묶이도록
    text = " ".join([r["title"], (r.get("signal") or {}).get("title", ""), (r.get("context") or {}).get("title", ""),
                     tw.get("text", "")[:200], tw.get("author") or ""])
    return coverage.words(text, STOP)


def fresh_points(r: dict) -> int:
    a = age_hours(r)
    return 3 if a <= 6 else 2 if a <= 12 else 1 if a <= 24 else 0


def tier_points(r: dict, tiers: dict) -> int:
    return 2 if r.get("tweet") else {1: 3, 2: 2, 3: 0}.get(tiers.get(r["source"], 2), 2)


def is_talk(r: dict) -> bool:
    return bool(r.get("video") or r.get("podcast"))


def off_topic(r: dict, broad: set) -> bool:
    """AI 순위에서 빼는 AI·기술 무관 후보.
    1. 범위가 넓은 매체(팟캐스트 차트·종합지·학술지)의 글 중 AI·기술 낱말이 없는 것.
       2026-11-30 실측: 수집함의 이런 후보 549개 중 글로 쓴 것 0개. 주말엔 이들이 60자리의 절반을 채우기도 했다.
    2. 기사에 붙은 반응 트윗(Techmeme X 토론의 context) 중 기사 제목과 트윗 모두 AI·기술 낱말이 없는 것.
       2026-11-30 실측: 'AI 무관'으로 건너뛴 반응 트윗 30개 중 28개(Substack·GTA VI·WhatsApp 반응 등)를 거른다.
       실제 글에 쓴 반응 트윗 39개 중 5개(화웨이 유죄·델 실적 등)도 걸리지만, 그 사건은 기사 자체가 순위에 남는다.
       기사 없이 들어온 트윗(특갤 등)에는 쓰지 않는다: 같은 관문이면 실제 쓴 트윗의 36%(GLM-5.4·리만 가설 등)가 빠진다."""
    if r["source"] in broad:
        return not AI_TECH.search(r["title"] + " " + r.get("summary", "")[:300])
    if (ctx := r.get("context")) and r.get("tweet"):
        return not AI_TECH.search(ctx.get("title", "") + " " + (r["tweet"].get("text") or r["title"]))
    return False


def item_score(r: dict, tiers: dict, broad: set, dc_signals: dict) -> tuple[int, list[str]]:
    why = []
    score = fresh_points(r) + tier_points(r, tiers)
    if r["source"] in broad and AI_TECH.search(r["title"]):
        score += 1  # 넓은 매체에서 AI·기술이 설명에 스친 게 아니라 제목(주제)인 글
        why.append("AI 주제")
    if sig := r.get("signal"):
        live = dc_signals.get(sig["url"], {})
        rec, views = live.get("recommend", 0), live.get("views", 0)
        pts = 2 + (3 if rec >= 40 else 2 if rec >= 20 else 1 if rec >= 10 else 0) + (1 if views >= 3000 else 0)
        score += pts
        why.append(f"특갤 추천{rec}·조회{views}")
    # 제목(+Techmeme 기사 제목, 특갤 제목)만 본다. 요약까지 보면 잡음이 커진다.
    # 급상승 목록(GitHub·허깅페이스)은 자체 지표로 점수를 받으므로 혁신 가산을 주지 않는다.
    text = " ".join([r["title"], (r.get("context") or {}).get("title", ""), (r.get("signal") or {}).get("title", "")])
    innov, biz = bool(INNOVATION.search(text)), bool(BUSINESS.search(text))
    if innov and not biz and r["source"] not in TRENDING_SOURCES:
        score += 2
        why.append("혁신")
    elif biz and not innov:
        score -= 1
    if (st := r.get("stars_today")) is not None:
        score += 2 if st >= 1000 else 1 if st >= 500 else 0
        why.append(f"GitHub 오늘 별{st}")
    if (tr := r.get("trending")) is not None:
        score += 2 if tr >= 300 else 1 if tr >= 100 else 0
        why.append(f"HF 급상승{tr:.0f}")
    if r.get("video"):
        why.append("영상")
    elif r.get("podcast"):
        why.append("팟캐스트")
    person = 2 if KEY_PEOPLE.search(" ".join([r["title"], r.get("summary", "")[:300], (r.get("tweet") or {}).get("author") or ""])) else 0
    if (r.get("video") or r.get("podcast")) and (guests := fame.guests(FAME, r["title"])):
        top = guests[0]  # 출연자 유명도: 위키백과 최근 30일 조회수 (collector/fame.py). 핵심 인물 점수와 겹치면 큰 쪽만
        fpts = next((pts for floor, pts in FAME_PTS if top["views"] >= floor), 0)
        person = max(person, fpts)
        why.append(f"출연 {top['name']} 위키 30일 조회 {top['views']:,}")
    score += person  # 핵심 인물·유명 인물의 발언·강연
    if (cr := r.get("chart_rank")) is not None:
        score += 2 if cr <= 25 else 1 if cr <= 100 else 0
        why.append(f"팟캐스트 차트 {cr}위")
    if (vw := r.get("views")) is not None:
        score += 2 if vw >= 100_000 else 1 if vw >= 20_000 else 0
        why.append(f"조회{vw:,}")
    if (ctx := r.get("context")) and ctx.get("headline_tweet"):
        score += 2
        why.append("Techmeme 헤드라인 트윗")
    return score, why


def economy_score(r: dict, kinds: dict, aged: set) -> tuple[int, list[str]]:
    """경제 후보 점수. 목표는 '투자 판단에 필요한 깊은 정보'(2026-11-28 사용자)라 출처 종류의 무게를 먼저 본다 (WRITING.md 2-1 순서).
    - 종류: 고수 원문(투자자 서한·매크로 필자·인터뷰) 4, 중앙은행·통계 기관 1, 시장 뉴스 제목(wire) 0
    - 신선도 6시간 3, 12시간 2, 24시간 1: 속보성 출처에만. 며칠 머무는 서한·연구(sources.json max_age_days)에는 주지 않는다
    - 이름난 투자자·중앙은행 수장 등의 발언 +2, 13F 공시 +4
    시장 뉴스 제목은 단독으로는 위에 오지 않고, 같은 사건 묶음의 출처 수로 기여한다.
    """
    why = []
    kind = kinds.get(r["source"], "original")
    score = {"original": 4, "institution": 1, "wire": 0}[kind]
    if kind == "wire":
        why.append("시장 뉴스 제목")
    if r["source"] not in aged:
        a = age_hours(r)
        score += 3 if a <= 6 else 2 if a <= 12 else 1 if a <= 24 else 0
    if ECON_PEOPLE.search(" ".join([r["title"], r.get("summary", "")[:300]])):
        score += 2
        why.append("핵심 인물")
    if r.get("filing"):
        score += 4
        why.append("13F 공시 — 비교 결과: " + (r["filing"].get("data") or "없음"))
    if r.get("video"):
        why.append("영상")
    return score, why


def cluster(rows: list[dict]) -> list[list[dict]]:
    groups: list[tuple[set[str], list[dict]]] = []
    for r in rows:
        tk = tokens(r)
        best = None
        for g in groups:
            shared = tk & g[0]
            if len(shared) >= 2 and len(shared) / max(1, min(len(tk), len(g[0]))) >= 0.34:
                best = g
                break
        if best:
            best[0].update(tk)
            best[1].append(r)
        else:
            groups.append((set(tk), [r]))
    return [g[1] for g in groups]


def transcript_note(r: dict, transcripts: Path, index: dict, tiers: dict) -> str:
    """영상 후보 아래에 붙는 자막 상태 한 줄. 글쓰기 작업이 상태마다 할 일은 WRITING.md 1절 5."""
    st = tq.status(r, index, transcripts, now(), tiers, SPEAKERS)
    vid = tq.video_id(r["url"]) or "-"
    if st == "have":
        return f"자막 있음: {transcripts / (vid + '.txt')}"
    if st == "wait":
        entry = index.get(vid)
        tries = f" (실패 {entry.get('attempts', 1)}회, 재시도 예정)" if entry and entry.get("error") else ""
        return f"자막 대기{tries} — Mac이 받는 중. 내용으로 건너뛸 게 아니면 skipped에 적지 말고 다음 실행으로 넘긴다"
    why = "자막 못 받음" if st == "gave_up" else "자막 수집 대상 아님"
    return f"{why} — 영상 설명·같은 발언을 다룬 보도로 확인한다"


def paywall_note(r: dict, handoff: Path, index: dict) -> str:
    """구독으로 받는 유료 기사(WSJ·NYT) 후보 아래에 붙는 본문 상태 한 줄. Techmeme 후보면 원문 주소로 본다. 글쓰기 작업이 상태마다 할 일은 WRITING.md 1절 5."""
    name = pq.site(r["url"])
    st = pq.status(r, index, handoff, now())
    if st == "have":
        return f"{name} 본문 있음: {handoff / pq.DIR / pq.filename(r['url'])}"
    if st == "wait":
        return f"{name} 본문 대기 — Mac이 받을 수 있다. 원문 확인 2단계(같은 사건 보도)로 쓰거나 다음 실행으로 넘긴다"
    return f"{name} 본문 못 받음 — 원문 확인 2단계(같은 사건 보도)로 확인한다"


FREE_LINKS = 4  # 후보 하나에 보여 줄 무료 보도 수


def techmeme_notes(story: dict, record: dict, paywall: bool, handoff: Path, index: dict) -> list[str]:
    """Techmeme 피드 후보 아래에 붙는 원문·무료 보도 줄. 글쓰기 작업은 이 순서로 확인한다 (WRITING.md 1절 5)."""
    url, outlet = story["original"], story.get("outlet") or "원 매체"
    paid = pq.paywalled(url)
    if not paid:
        lines = [f"원문(무료, {outlet}): {url} — 헤드라인 대신 이 글을 열어 확인한다"]
    else:
        lines = [f"원문({paid}, 유료): {url}"]
        if paywall and pq.site(url):
            lines.append(paywall_note({**record, "url": url}, handoff, index))
        free = [x for x in story.get("more", []) if not pq.paywalled(x["url"])][:FREE_LINKS]
        lines.append("무료 보도: " + " · ".join(f"{x['name']} {x['url']}" for x in free) if free
                     else "무료 보도 없음")
        if not pq.site(url):  # 구독 본문을 못 받는 유료 단독은 한국 언론이 자세히 옮긴 경우가 많다
            lines.append('한국 언론: python3 collector/naver_news.py "<한국어 검색어>" — 무료 보도에 핵심이 없을 때')
    return lines


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=60)
    ap.add_argument("--econ-top", type=int, default=30)
    ap.add_argument("--primary-dir", type=Path, help="GPT 원문 수집 파일이 있는 폴더")
    args = ap.parse_args()

    srcs = json.loads((ROOT / "collector" / "sources.json").read_text())["sources"]
    tiers = {s["id"]: s.get("tier", 2) for s in srcs}
    broad = {s["id"] for s in srcs if s.get("broad")}
    dc_path = DATA / "dc_signals.json"
    dc_signals = json.loads(dc_path.read_text()) if dc_path.exists() else {}
    written = written_urls()
    transcripts = ROOT.parent / "ai-brief-transcripts"  # Mac이 받아 둔 자막 (글쓰기 작업이 함께 clone)
    t_index = tq.load_index(transcripts)
    p_index = pq.load_index(transcripts)
    tm_stories = tm.load(DATA / "techmeme_stories.json")
    prefs_model = preferences.Preferences(now())

    candidates = load_candidates()
    windows = {x["id"]: max(WINDOW_H, x.get("max_age_days", 0) * 24) for x in srcs}

    def in_window(r: dict) -> bool:
        if r.get("video") or r.get("podcast"):
            return age_hours(r) <= max(VIDEO_WINDOW_H, windows.get(r["source"], 0))
        return age_hours(r) <= windows.get(r["source"], WINDOW_H)

    fresh = [r for r in candidates if in_window(r)]
    # 같은 URL 중복 제거
    fresh = list({r["url"].rstrip("/"): r for r in fresh}.values())
    skipped = skipped_urls()
    fresh = [r for r in fresh if r["url"].rstrip("/") not in skipped and r["url"].rstrip("/") not in written]
    covers = coverage.Coverage(now(), STOP, prefs_model.embedder, preferences.inbox_records())
    econ_sources = {x["id"] for x in srcs if x.get("category") in ECON_CATEGORIES}
    kinds = {x["id"]: "wire" if x.get("wire") else "institution" if x.get("institution") else "original" for x in srcs}
    aged = {x["id"] for x in srcs if x.get("max_age_days")}
    ai_rows = [r for r in fresh if r["source"] not in econ_sources]
    n_off = sum(off_topic(r, broad) for r in ai_rows)
    ai_rows = [r for r in ai_rows if not off_topic(r, broad)]
    econ_rows = [r for r in fresh if r["source"] in econ_sources]

    def rank(rows: list[dict], score, explore: bool = True) -> list[dict]:
        """explore: 탐색 후보(취향 밖 화제)를 뽑을지. 탐색 몫은 AI 섹션 규칙이다 (WRITING.md 1절 3)."""
        ranked = []
        for g in cluster(rows):
            scored = [(score(r), r) for r in g]
            scored.sort(key=lambda x: -x[0][0])
            (best_score, why), lead = scored[0]
            sources = {r["source"] for r in g}
            bonus = min(3, len(sources) - 1)
            toks = [tokens(r) for r in g]
            # 이미 쓴 사건도 버리지 않는다: 새 사실이면 카드·정리 글 갱신 후보 (WRITING.md 1절 3, 6-4)
            post = covers.by_words(set().union(*toks)) or covers.by_meaning([preferences.candidate_text(r) for r in g], toks)
            ranked.append({"base": best_score + bonus, "lead": lead, "members": [r for _, r in scored], "why": why,
                           "n_sources": len(sources), "done": bool(post), "post": post})
        prefs = prefs_model.score_groups([x["members"] for x in ranked])
        for x, p in zip(ranked, prefs):
            x["score"] = x["base"] + p.points
            x["why"] = x["why"] + p.why
        for i in prefs_model.explore([x["base"] for x in ranked], prefs, [x["done"] for x in ranked]) if explore else []:
            ranked[i]["explore"] = True
        ranked.sort(key=lambda x: (-x["score"], age_hours(x["lead"])))
        # 인터뷰·강연 몫: 영상·팟캐스트는 신선도에서 속보를 못 이겨 상위 밖으로 밀리기 쉽다. 그들끼리 겨룬 상위 몇 개는 늘 보인다.
        # 그들끼리는 신선도(시간 단위)와 출처 등급을 빼고 겨룬다 — 인터뷰는 며칠씩 읽히고, 무게는 출연자·화제성(유명도·차트·조회수)에 있다
        talks = [x for x in ranked if not x["done"] and is_talk(x["lead"])]
        talks.sort(key=lambda x: -(x["score"] - fresh_points(x["lead"]) - tier_points(x["lead"], tiers)))
        for x in talks[:TALK_N]:
            x["talk"] = True
        return ranked

    def item_lines(label: str, x: dict, paywall: bool) -> list[str]:
        lead = x["lead"]
        flags = []
        if x["n_sources"] > 1:
            flags.append(f"출처 {x['n_sources']}곳")
        if x["done"]:
            flags.append(f"이미 쓴 글 후보: {x['post']} — 같은 사건인지 확인하고, 새 사실이면 카드·정리 글 갱신(6-4)")
        if x.get("explore"):
            flags.append("탐색 후보")
        if x.get("talk"):
            flags.append("인터뷰·강연 몫")
        flags += x["why"]
        lead_text = " ".join([lead["title"], lead.get("summary", "")[:300], (lead.get("tweet") or {}).get("author") or "",
                              (lead.get("signal") or {}).get("title", "")])
        if KEY_PEOPLE.search(lead_text):
            flags.insert(0, "핵심 인물 발언 — 의견이어도 싣는다")
        out = [f"{label}. **{x['score']}점** · {age_hours(lead):.0f}시간 전 · {lead['source_name']} — {display_title(lead)[:110]}"]
        if flags:
            out.append(f"   - {' · '.join(flags)}")
        for m in x["members"]:
            out.append(f"   - {m['source']}: {m['url']}")
            if m.get("video"):
                out.append("     " + transcript_note(m, transcripts, t_index, tiers))
            elif story := tm.story(m, tm_stories):
                out += ["     " + line for line in techmeme_notes(story, m, paywall, transcripts, p_index)]
            elif paywall and pq.site(m["url"]):
                out.append("     " + paywall_note(m, transcripts, p_index))
        return out

    def render(ranked: list[dict], top: int, paywall: bool = True) -> list[str]:
        """paywall: 유료 기사 본문 상태 줄을 붙일지. Mac은 AI 기사만 받으므로 경제 순위에는 붙이지 않는다 (mac_paywall.py).
        이미 쓴 사건은 순위 자리를 차지하지 않게 맨 아래 따로 모은다 (collector/coverage.py)."""
        out = []
        new = [x for x in ranked if not x["done"]]
        followups = [x for x in ranked if x["done"]]
        # 탐색 후보는 관심 감점으로 상위 밖에 밀려났어도 보인다
        shown = [(i, x) for i, x in enumerate(new, 1) if i <= top or x.get("explore") or x.get("talk")]
        explore = [(i, x) for i, x in shown if x.get("explore")]
        if explore:
            out += ["탐색 후보 (취향과 무관하게 화제성이 높은 것. WRITING.md 1절 3): "
                    + ", ".join(f"{i}위" for i, _ in explore), ""]
        talk = [(i, x) for i, x in shown if x.get("talk")]
        if talk:
            out += ["인터뷰·강연 몫 (영상·팟캐스트끼리 겨룬 상위. 순위가 낮아도 검토한다): "
                    + ", ".join(f"{i}위" for i, _ in talk), ""]
        for i, x in shown:
            out += item_lines(str(i), x, paywall)
        if followups:
            out += ["", f"### 이미 쓴 사건의 새 출처 ({len(followups)}개, 위 {top}자리와 별도 — 끝까지 검토. WRITING.md 1절 3)", ""]
            for j, x in enumerate(followups, 1):
                out += item_lines(f"후속 {j}", x, paywall)
        return out

    ai_ranked = rank(ai_rows, lambda r: item_score(r, tiers, broad, dc_signals))
    econ_ranked = rank(econ_rows, lambda r: economy_score(r, kinds, aged), explore=False)

    lines = [f"# 후보 순위표 ({now().astimezone(dt.timezone(dt.timedelta(hours=9))).strftime('%m월 %d일 %H:%M')} KST)",
             "", f"AI: 발표 {WINDOW_H}시간 이내 후보 {len(ai_rows)}개(AI·기술 무관 {n_off}개 제외) → 사건 {len(ai_ranked)}개로 묶음. "
                 f"새 사건 상위 {args.top}개, 이미 쓴 사건 {sum(x['done'] for x in ai_ranked)}개는 따로.",
             f"경제: 출처별 신선도 한도 안의 후보 {len(econ_rows)}개 → 사건 {len(econ_ranked)}개. 상위 {args.econ_top}개 (맨 아래 '경제 순위').",
             "점수 구성은 collector/rank.py 맨 위 설명 참고. 위에서부터 검토한다.", prefs_model.status() + ".",
             "이미 쓴 사건 찾기: " + ("낱말·의미" if covers.meaning_on else "낱말만 (의미 비교 꺼짐 — 내용 유사도 줄 참고)")
             + ("" if covers.rare_on else " · 흔한 낱말 거르기 꺼짐(wordfreq 설치 실패)") + ".", ""]
    from gpt_primary_sources.review import section
    lines += section(args.primary_dir or transcripts, candidates, written | skipped, now())
    lines += ["## 기존 사건 순위", ""]
    lines += render(ai_ranked, args.top)
    lines += ["", "## 경제 순위", "", "경제 섹션 후보 (WRITING.md 2-1). AI 순위와 따로 겨룬다.", ""]
    lines += render(econ_ranked, args.econ_top, paywall=False)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
