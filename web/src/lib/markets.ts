// 미국 지수 투자 지표. collector/markets.py가 FRED·FactSet·실러 자료에서 받아 src/data/markets/에 적는다.
// latest.json은 '지수 지표' 화면이, snapshots/<날짜>.json은 그 날짜에 쓴 주간 지수 글이 읽는다 (WRITING.md 6-7).
// 과거 국면 값도 스크립트가 원자료에서 계산한 것이라, 화면은 받은 숫자를 그릴 뿐 계산하거나 지어내지 않는다.

export interface MarketRef {
  label: string;
  value: number;
  date?: string; // 국면의 최고·최저가 나온 날(월별 자료는 YYYY-MM), n년 전 값의 날
}

export interface MarketIndicator {
  key: string;
  group: string;
  label: string;
  unit: '%' | '%p' | '배' | 'pt';
  digits: number; // 소수 자릿수. 지표 안의 모든 값을 같은 자릿수로 적는다
  value: number;
  asof: string; // YYYY-MM-DD, 월별 자료는 YYYY-MM
  refs: MarketRef[];
  source: { name: string; url: string };
  extra?: { level_label: string; level: number; high: number; high_date: string; history_from: string };
}

export interface MarketDoc {
  generated_at: string;
  groups: Record<string, string>;
  indicators: MarketIndicator[];
  failures: { key: string; error: string }[];
}

const latestFile = import.meta.glob<MarketDoc>('../data/markets/latest.json', { eager: true, import: 'default' });
const snapshotFiles = import.meta.glob<MarketDoc>('../data/markets/snapshots/*.json', { eager: true, import: 'default' });

export function latestMarkets(): MarketDoc {
  const doc = Object.values(latestFile)[0];
  if (!doc) throw new Error('src/data/markets/latest.json이 없음: python3 collector/markets.py를 먼저 실행');
  return doc;
}

/** 주간 지수 글이 가리킨 날짜의 고정본. 없으면 빌드를 멈춘다 (숫자를 지어내지 않게). */
export function marketSnapshot(date: string, where: string): MarketDoc {
  const doc = snapshotFiles[`../data/markets/snapshots/${date}.json`];
  if (!doc) throw new Error(`${where}: markets 고정본 ${date}.json이 없음 (python3 collector/markets.py --snapshot)`);
  return doc;
}

/** 묶음 순서대로 지표를 나눈다 (밸류에이션 → 지수 → 위험 심리 → 금리) */
export function groupedIndicators(doc: MarketDoc): { key: string; label: string; items: MarketIndicator[] }[] {
  return Object.entries(doc.groups)
    .map(([key, label]) => ({ key, label, items: doc.indicators.filter((i) => i.group === key) }))
    .filter((g) => g.items.length > 0);
}

/** 17.1배 · -28.0% · 1.61%p · 26.8 (VIX는 단위 없이) */
export function marketValue(v: number, i: Pick<MarketIndicator, 'unit' | 'digits'>): string {
  const n = v.toLocaleString('ko-KR', { minimumFractionDigits: i.digits, maximumFractionDigits: i.digits });
  return i.unit === 'pt' ? n : `${n}${i.unit}`;
}

/** 2026-11-25 → 2026년 11월 25일 · 2026-11 → 2026년 11월 */
export function marketDate(s: string): string {
  const [y, m, d] = s.split('-').map(Number);
  return d ? `${y}년 ${m}월 ${d}일` : `${y}년 ${m}월`;
}

/** 국면 줄 이름 뒤에 붙일 때: 이름에 연도가 이미 있으면 달만 (2008년 금융위기 · 11월), 달까지 있으면 없음 (2020년 3월 코로나 폭락) */
export function refNote(ref: MarketRef): string | undefined {
  if (!ref.date) return undefined;
  const [y, m] = ref.date.split('-').map(Number);
  if (ref.label.includes(`${y}년 ${m}월`)) return undefined;
  return ref.label.startsWith(`${y}`) ? `${m}월` : `${y}년 ${m}월`;
}
