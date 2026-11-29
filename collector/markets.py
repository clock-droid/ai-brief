"""미국 지수 투자 지표 → 사이트의 '지수 지표' 화면 (/econ/market/)과 주간 지수 글 (WRITING.md 6-7).

숫자마다 과거 국면(2008년 금융위기, 2020년 3월, 2022년 약세장 …)과 평균을 함께 계산해 둔다.
'지금 값'만 보여 주는 화면은 흔하니, 지금이 과거의 어느 때와 닮았는지 견줄 기준선을 붙이는 것이 목적이다 (사용자 선택 2026-11-29).
기준선 값은 손으로 적지 않는다. 국면은 기간만 정해 두고, 그 기간의 최고·최저를 원자료에서 계산한다.

    python3 collector/markets.py              # 받아서 web/src/data/markets/latest.json 갱신
    python3 collector/markets.py --snapshot   # 위 + 오늘(KST) 날짜로 고정본 저장 (주간 글이 가리킴)
                                              #   이번 주 금요일(미국) 지수 종가가 들어온 뒤에만 저장한다
    python3 collector/markets.py --snapshot --allow-stale   # 금요일 휴장 등으로 금요일 종가가 끝내 없을 때

- 출처
  · FRED(세인트루이스 연준) fredgraph.csv: 키 불필요. FRED는 낯선 User-Agent를 붙이면 응답 없이 끊겨서(2026-11-29 시험)
    파이썬 기본 User-Agent 그대로 보낸다. S&P 500은 저작권 때문에 FRED에 10년치만 있다.
  · FactSet Earnings Insight(매주 금요일 무료 PDF): S&P 500 선행 12개월 PER과 FactSet이 계산한 5년·10년 평균.
    선행 PER의 무료 시계열은 없어서 과거 국면 대신 보고서의 평균을 기준선으로 쓴다.
  · 실러 교수 자료(shillerdata.com의 ie_data.xls): 1871년부터의 월별 CAPE. 파일 주소는 매번 바뀌니 홈페이지에서 찾는다.
- 저장소에는 화면에 보이는 값(지금 값·기준선·날짜)만 올리고 원자료 시계열은 올리지 않는다.
- 한 출처가 실패하면 그 지표는 직전 값을 그대로 두고 failures에 적는다. 화면은 지표마다 기준일을 보여 주니 오래된 값이 드러난다.
  하나도 받지 못하면 파일을 건드리지 않는다 (받은 시각만 새로 찍혀 옛 숫자가 새것처럼 보이지 않게).
- FRED의 S&P 500은 최근 10년만 남는 이동 창이라 2020년 국면은 2028년 2월에 창 밖으로 나간다.
  이미 계산해 둔 과거 국면 값은 창 밖으로 나가도 직전 파일에서 그대로 이어받는다 (merge_previous).
- 필요한 패키지: xlrd(실러 엑셀), pypdf(FactSet PDF, 없으면 pdftotext 명령). 없으면 그 지표만 실패한다.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "web" / "src" / "data" / "markets"
LATEST = OUT_DIR / "latest.json"
SNAP_DIR = OUT_DIR / "snapshots"
KST = dt.timezone(dt.timedelta(hours=9))
BROWSER_UA = "Mozilla/5.0"  # FactSet·실러 사이트는 기본 파이썬 UA를 막는다. FRED는 반대로 기본 UA만 받는다.

# 과거 국면: (이름, 시작, 끝). 값은 지표마다 이 기간의 최고(max)나 최저(min)를 원자료에서 계산한다.
# 이름에 달을 넣지 않는다: 최고·최저가 나온 달은 지표마다 달라서 화면이 계산된 날짜로 따로 적는다.
EPISODES: dict[str, tuple[str, str, str]] = {
    "dotcom_peak": ("닷컴 버블 정점", "1999-10-01", "2000-06-30"),
    "dotcom_bust": ("닷컴 붕괴", "2000-03-01", "2002-12-31"),
    "gfc": ("2008년 금융위기", "2008-09-01", "2009-06-30"),
    "covid": ("코로나 폭락", "2020-02-15", "2020-04-30"),
    "bear22": ("2022년 약세장", "2022-01-01", "2022-12-31"),
    "inversion": ("2022~24년 장단기 역전", "2022-07-01", "2024-09-30"),
    "peak23": ("2023년 금리 정점", "2023-07-01", "2023-12-31"),
}

# 기준선 종류: ("episode", 국면 키, "max"|"min") · ("avg_all",) 기록 전체 평균 · ("avg_years", n) 최근 n년 평균 · ("ago_years", n) n년 전 값
GROUPS = {"valuation": "밸류에이션", "index": "지수", "risk": "위험 심리", "rates": "금리"}

FRED_INDICATORS: list[dict] = [
    {
        "key": "sp500_drawdown", "group": "index", "label": "S&P 500 고점 대비", "unit": "%", "series": "SP500",
        "transform": "drawdown", "level_label": "S&P 500",
        "refs": [("episode", "covid", "min"), ("episode", "bear22", "min")],
    },
    {
        "key": "ndx_drawdown", "group": "index", "label": "나스닥 100 고점 대비", "unit": "%", "series": "NASDAQ100",
        "transform": "drawdown", "level_label": "나스닥 100",
        "refs": [("episode", "dotcom_bust", "min"), ("episode", "gfc", "min"), ("episode", "covid", "min"),
                 ("episode", "bear22", "min")],
    },
    {
        "key": "vix", "group": "risk", "label": "VIX (변동성 지수)", "unit": "pt", "series": "VIXCLS",
        "refs": [("avg_all",), ("episode", "gfc", "max"), ("episode", "covid", "max"), ("episode", "bear22", "max")],
    },
    {
        # 하이일드 스프레드(BAMLH0A0HYM2)는 FRED에 3년치만 있어 과거 국면과 견줄 수 없다 → 1986년부터 있는 Baa 회사채 가산금리
        "key": "baa_spread", "group": "risk", "label": "회사채 가산금리 (Baa − 10년물)", "unit": "%p", "series": "BAA10Y",
        "refs": [("avg_all",), ("episode", "gfc", "max"), ("episode", "covid", "max"), ("episode", "bear22", "max")],
    },
    {
        "key": "us10y", "group": "rates", "label": "미국 10년물 국채 금리", "unit": "%", "series": "DGS10",
        "refs": [("ago_years", 1), ("avg_years", 10), ("episode", "covid", "min"), ("episode", "peak23", "max")],
    },
    {
        "key": "real10y", "group": "rates", "label": "10년물 실질금리 (물가연동채)", "unit": "%", "series": "DFII10",
        "refs": [("ago_years", 1), ("avg_years", 10), ("episode", "covid", "min"), ("episode", "peak23", "max")],
    },
    {
        "key": "curve_2s10s", "group": "rates", "label": "장단기 금리차 (10년 − 2년)", "unit": "%p", "series": "T10Y2Y",
        "refs": [("ago_years", 1), ("avg_all",), ("episode", "inversion", "min")],
    },
    {
        "key": "fed_funds", "group": "rates", "label": "연준 기준금리 (실효)", "unit": "%", "series": "DFF",
        "refs": [("ago_years", 1), ("episode", "covid", "min"), ("episode", "peak23", "max")],
    },
]
CAPE_REFS = [("avg_all",), ("episode", "dotcom_peak", "max"), ("episode", "gfc", "min"), ("episode", "bear22", "min")]
ORDER = ["forward_pe", "cape", "sp500_drawdown", "ndx_drawdown", "vix", "baa_spread", "us10y", "real10y", "curve_2s10s",
         "fed_funds"]

Series = list  # [(date, float)], 날짜 오름차순


# ---------- 받기 ----------

def _get(url: str, ua: str | None = None, timeout: int = 60) -> bytes:
    headers = {"User-Agent": ua} if ua else {}
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout) as resp:
        return resp.read()


def fred_series(series_id: str) -> Series:
    raw = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}").decode()
    rows = list(csv.reader(io.StringIO(raw)))[1:]
    out = [(dt.date.fromisoformat(d), float(v)) for d, v in rows if v not in ("", ".")]
    if not out:
        raise RuntimeError(f"FRED {series_id}: 값이 없음")
    time.sleep(0.3)
    return out


def shiller_cape() -> tuple[Series, str]:
    import xlrd  # 클라우드에서는 WRITING.md 1절의 pip 줄로 설치된다

    home = _get("https://www.shillerdata.com/", BROWSER_UA).decode("utf-8", "ignore")
    m = re.search(r'(?:https?:)?//[^"\'\s]+/ie_data\.xls[^"\'\s]*', home)
    if not m:
        raise RuntimeError("shillerdata.com에서 ie_data.xls 링크를 못 찾음")
    url = m.group(0) if m.group(0).startswith("http") else "https:" + m.group(0)
    sheet = xlrd.open_workbook(file_contents=_get(url, BROWSER_UA)).sheet_by_name("Data")
    header = [str(sheet.cell_value(7, c)).strip() for c in range(sheet.ncols)]
    date_col, cape_col = header.index("Date"), header.index("CAPE")
    out: Series = []
    for r in range(8, sheet.nrows):
        d, v = sheet.cell_value(r, date_col), sheet.cell_value(r, cape_col)
        if not isinstance(d, float) or not isinstance(v, float):
            continue
        year = int(d)
        month = round((d - year) * 100)  # 2026.1 = 2026년 10월, 2026.01 = 1월
        out.append((dt.date(year, month, 1), v))
    if not out:
        raise RuntimeError("실러 자료에서 CAPE 값을 못 읽음")
    return out, url


def _pdf_text(data: bytes) -> str:
    try:
        from pypdf import PdfReader

        return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(data)).pages[:6])
    except ImportError:
        if not shutil.which("pdftotext"):
            raise RuntimeError("PDF를 읽을 pypdf도 pdftotext도 없음")
        with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
            f.write(data)
            f.flush()
            return subprocess.run(["pdftotext", "-l", "6", f.name, "-"], capture_output=True, text=True, check=True).stdout


def factset_forward_pe(today: dt.date) -> dict:
    """최근 3주 안의 Earnings Insight를 새것부터 찾는다 (보통 금요일, 휴일이면 다른 요일)."""
    base = "https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/"
    for back in range(0, 22):
        d = today - dt.timedelta(days=back)
        url = f"{base}EarningsInsight_{d:%m%d%y}.pdf"
        try:
            data = _get(url, BROWSER_UA, timeout=30)
        except Exception:
            continue
        if not data.startswith(b"%PDF"):
            continue
        text = re.sub(r"\s+", " ", _pdf_text(data))
        # pypdf는 "12 -month"처럼 띄어 읽는다. 값과 평균은 문장 두 개에 걸쳐 있다 ("… is 17.1. This P/E ratio is below the 5-year average (19.8) …")
        m = re.search(
            r"forward 12 ?-month P/E ratio (?:for the S&P 500 )?is (\d+\.\d)\b.{0,120}?5-year average \((\d+\.\d)\)"
            r".{0,80}?10-year average \((\d+\.\d)\)",
            text,
            re.I,
        )
        if not m:
            raise RuntimeError(f"{url}: 선행 PER 문장을 못 찾음 (보고서 문구가 바뀜)")
        return {"value": float(m.group(1)), "avg5": float(m.group(2)), "avg10": float(m.group(3)), "date": d, "url": url}
    raise RuntimeError("최근 3주 안의 FactSet Earnings Insight를 못 찾음")


# ---------- 계산 ----------

def drawdown(s: Series) -> tuple[Series, list]:
    """고점 대비 하락률(%) 시계열과, 날짜마다 그때까지의 고점 (날짜, 값)."""
    out, highs = [], []
    hi_d, hi = s[0]
    for d, v in s:
        if v >= hi:
            hi_d, hi = d, v
        out.append((d, (v / hi - 1) * 100))
        highs.append((hi_d, hi))
    return out, highs


def episode_drawdown(raw: Series, key: str, lookback_years: int = 2) -> dict | None:
    """국면 동안의 가장 깊은 하락률. 고점은 국면 시작 2년 전부터 잰다.
    기록 전체의 고점에서 재면 2008년 나스닥이 2000년 고점 대비(-78%)로 나와 닷컴 붕괴가 섞인다 → 그 국면 직전 고점 대비(-54%)."""
    name, start, end = EPISODES[key]
    start_d, end_d = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    from_d = _shift_years(start_d, lookback_years)
    if raw[0][0] > from_d:
        return None
    hi, worst = None, None
    for d, v in raw:
        if d < from_d or d > end_d:
            continue
        hi = v if hi is None or v > hi else hi
        if d >= start_d and (worst is None or v / hi - 1 < worst[1]):
            worst = (d, v / hi - 1)
    if worst is None:
        return None
    return {"label": name, "value": worst[1] * 100, "date": worst[0].isoformat(), "episode": key, "extreme": "min"}


def _window(s: Series, start: dt.date, end: dt.date) -> Series:
    return [(d, v) for d, v in s if start <= d <= end]


def _shift_years(d: dt.date, n: int) -> dt.date:
    try:
        return d.replace(year=d.year - n)
    except ValueError:  # 2월 29일
        return d.replace(year=d.year - n, day=28)


def reference(s: Series, ref: tuple, monthly: bool = False) -> dict | None:
    """기준선 하나. 기록이 그 기간을 덮지 못하면 None (지어내지 않는다)."""
    first, last = s[0][0], s[-1][0]
    kind = ref[0]
    if kind == "avg_all":
        return {"label": f"{first.year}년 이후 평균", "value": mean(v for _, v in s)}
    if kind == "avg_years":
        start = _shift_years(last, ref[1])
        if first > start:
            return None
        return {"label": f"최근 {ref[1]}년 평균", "value": mean(v for d, v in s if d > start)}
    if kind == "ago_years":
        target = _shift_years(last, ref[1])
        before = [(d, v) for d, v in s if d <= target]
        if not before:
            return None
        d, v = before[-1]
        return {"label": f"{ref[1]}년 전", "value": v, "date": d.isoformat()}
    _, key, how = ref
    name, start, end = EPISODES[key]
    start_d, end_d = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    if monthly:
        start_d = start_d.replace(day=1)
    if first > start_d:
        return None
    win = _window(s, start_d, end_d)
    if not win:
        return None
    d, v = (max if how == "max" else min)(win, key=lambda x: x[1])
    return {"label": name, "value": v, "date": d.strftime("%Y-%m") if monthly else d.isoformat(), "episode": key,
            "extreme": how}


def _rounded(entry: dict, digits: int) -> dict:
    """화면에 보일 자릿수로 줄인다: 배율·지수·하락률은 1자리, 금리는 2자리 (원자료 자릿수)."""
    entry["digits"] = digits  # 화면이 같은 자릿수로 적게 (-28.0%가 -28%로 줄지 않게)
    entry["value"] = round(entry["value"], digits)
    for r in entry["refs"]:
        r["value"] = round(r["value"], digits)
    return entry


def from_fred(spec: dict) -> dict:
    raw = fred_series(spec["series"])
    s = raw
    extra = {}
    if spec.get("transform") == "drawdown":
        s, highs = drawdown(raw)
        (hi_d, hi), (last_d, level) = highs[-1], raw[-1]
        extra = {"level_label": spec["level_label"], "level": round(level, 2), "high": round(hi, 2),
                 "high_date": hi_d.isoformat(), "history_from": raw[0][0].isoformat()}
    if spec.get("transform") == "drawdown":
        refs = [episode_drawdown(raw, ref[1]) if ref[0] == "episode" else reference(s, ref) for ref in spec["refs"]]
    else:
        refs = [reference(s, ref) for ref in spec["refs"]]
    refs = [r for r in refs if r]
    last_d, last_v = s[-1]
    return _rounded({
        "key": spec["key"], "group": spec["group"], "label": spec["label"], "unit": spec["unit"],
        "value": last_v, "asof": last_d.isoformat(), "refs": refs, **({"extra": extra} if extra else {}),
        "source": {"name": "FRED (세인트루이스 연준)", "url": f"https://fred.stlouisfed.org/series/{spec['series']}"},
    }, 1 if spec["unit"] in ("%", "pt") and spec["group"] != "rates" else 2)


def from_shiller() -> dict:
    s, url = shiller_cape()
    refs = [r for r in (reference(s, ref, monthly=True) for ref in CAPE_REFS) if r]
    last_d, last_v = s[-1]
    return _rounded({
        "key": "cape", "group": "valuation", "label": "S&P 500 CAPE (실러 PER)", "unit": "배",
        "value": last_v, "asof": last_d.strftime("%Y-%m"), "refs": refs,
        "source": {"name": "로버트 실러 교수 자료", "url": "https://www.shillerdata.com/"},
    }, 1)


def from_factset(today: dt.date) -> dict:
    f = factset_forward_pe(today)
    return _rounded({
        "key": "forward_pe", "group": "valuation", "label": "S&P 500 선행 PER (12개월)", "unit": "배",
        "value": f["value"], "asof": f["date"].isoformat(),
        "refs": [{"label": "5년 평균", "value": f["avg5"]}, {"label": "10년 평균", "value": f["avg10"]}],
        "source": {"name": "FactSet Earnings Insight", "url": f["url"]},
    }, 1)


# ---------- 저장 ----------

def collect(today: dt.date) -> tuple[list[dict], list[dict]]:
    jobs = [("forward_pe", lambda: from_factset(today)), ("cape", from_shiller)]
    jobs += [(spec["key"], lambda spec=spec: from_fred(spec)) for spec in FRED_INDICATORS]
    got, failures = [], []
    for key, job in jobs:
        try:
            got.append(job())
        except Exception as e:  # 한 출처가 막혀도 나머지는 받는다
            failures.append({"key": key, "error": f"{type(e).__name__}: {e}"[:300]})
    return got, failures


def _keep_closed_episodes(new: dict, old: dict) -> dict:
    """원자료 창(FRED S&P 500 10년)이 밀려 이번에 계산하지 못한 과거 국면 값은 직전 파일의 값을 이어받는다.
    끝난 국면의 최저·최고는 다시 바뀌지 않는다. 평균·n년 전처럼 늘 다시 계산하는 값은 이어받지 않는다."""
    have = {r.get("episode") for r in new["refs"]}
    kept = [r for r in old["refs"] if r.get("episode") in EPISODES and r["episode"] not in have]
    if not kept:
        return new
    kept = [{**r, "label": EPISODES[r["episode"]][0]} for r in kept]  # 이름은 지금 EPISODES 것으로
    order = [r.get("episode") or r["label"] for r in old["refs"]]
    rank = lambda r: order.index(r.get("episode") or r["label"]) if (r.get("episode") or r["label"]) in order else len(order)
    return {**new, "refs": sorted(new["refs"] + kept, key=rank)}


def merge_previous(got: list[dict], failures: list[dict]) -> list[dict]:
    prev = json.loads(LATEST.read_text()) if LATEST.exists() else {"indicators": []}
    by_key = {i["key"]: i for i in prev["indicators"]}
    by_key.update({i["key"]: _keep_closed_episodes(i, by_key[i["key"]]) if i["key"] in by_key else i for i in got})
    for f in failures:
        if f["key"] in by_key:
            f["kept_previous_asof"] = by_key[f["key"]]["asof"]
    return [by_key[k] for k in ORDER if k in by_key]


def last_us_friday(now: dt.datetime) -> dt.date:
    """미국 동부 날짜로 가장 최근 금요일 (그날이 금요일이면 그날). 서머타임 차이 1시간은 무시해도 된다: 판정은 날짜 단위."""
    us = now.astimezone(dt.timezone(dt.timedelta(hours=-5))).date()
    return us - dt.timedelta(days=(us.weekday() - 4) % 7)


def week_closed(indicators: list[dict], now: dt.datetime) -> tuple[bool, str, dt.date]:
    """주간 글은 그 주 마지막 종가가 들어온 뒤에 쓴다. 토요일 0시(KST)는 미국 금요일 장중이라 금요일이 빠진다.
    FRED는 지수마다 갱신이 늦는 날이 달라(2026-11-29: 나스닥 100은 금요일, S&P 500은 수요일까지) 두 지수 중 더 최근 기준일을 본다."""
    friday = last_us_friday(now)
    dates = [i["asof"] for i in indicators if i["key"] in ("sp500_drawdown", "ndx_drawdown")]
    latest = max(dates) if dates else ""
    return latest >= friday.isoformat(), latest, friday


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--snapshot", action="store_true", help="오늘(KST) 날짜 고정본도 저장 (주간 지수 글용)")
    ap.add_argument("--allow-stale", action="store_true", help="금요일 종가가 없어도 고정본 저장 (금요일 휴장 등)")
    args = ap.parse_args()

    now = dt.datetime.now(KST)
    got, failures = collect(now.date())
    if not got:
        sys.exit("! 받은 지표가 하나도 없음 → 파일을 그대로 둔다: " + json.dumps(failures, ensure_ascii=False))
    indicators = merge_previous(got, failures)
    doc = {
        "generated_at": now.isoformat(timespec="minutes"),
        "groups": GROUPS,
        "indicators": indicators,
        "failures": failures,
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    LATEST.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    for i in indicators:
        refs = " · ".join(f"{r['label']} {r['value']}" for r in i["refs"])
        print(f"{i['label']}: {i['value']}{i['unit']} ({i['asof']}) | {refs}")
    for f in failures:
        kept = f" → 직전 값 유지({f['kept_previous_asof']})" if "kept_previous_asof" in f else ""
        print(f"! {f['key']} 실패: {f['error']}{kept}")
    if args.snapshot:
        closed, latest, friday = week_closed(indicators, now)
        if not closed and not args.allow_stale:
            print(f"! 고정본 보류: 지수 기준일 {latest or '없음'} < 이번 주 금요일 {friday}. 금요일 종가가 들어온 뒤 다시 실행")
            sys.exit(2)
        SNAP_DIR.mkdir(parents=True, exist_ok=True)
        snap = SNAP_DIR / f"{now.date().isoformat()}.json"
        snap.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
        print(f"고정본: {snap.relative_to(ROOT)}  (글 frontmatter: markets: {now.date().isoformat()})")


if __name__ == "__main__":
    main()
