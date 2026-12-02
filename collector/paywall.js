// Aside REPL: 로그인된 Aside 브라우저로 기사 하나를 열어 본문 문단을 읽는다 (읽기 전용).
// Python(mac_paywall.py)이 input = {url, paragraphs, title_suffix, locked_selector?, locked_text?}을 앞에 붙여 실행한다
// (사이트별 값은 paywall_queue.SITES).
const page = await openTab(input.url);
try {
  await page.waitForSelector(input.paragraphs, {timeout: 20000}).catch(() => {});
  await page.waitForTimeout(3000);
  const result = await page.evaluate((input) => {
    const paragraphs = [...document.querySelectorAll(input.paragraphs)]
      .map(p => p.innerText.trim()).filter(Boolean);
    const head = document.body.innerText.slice(0, 4000);
    // 로그인이 풀리면 앞 몇 문단과 구독·로그인 안내만 보인다
    const gate = !!(input.locked_selector && document.querySelector(input.locked_selector));
    const text = !!(input.locked_text && paragraphs.length <= 3 && new RegExp(input.locked_text, "i").test(head));
    return {
      title: document.title.endsWith(input.title_suffix) ? document.title.slice(0, -input.title_suffix.length) : document.title,
      paragraphs,
      locked: gate || text,
    };
  }, input);
  console.log("RESULT " + JSON.stringify(result));
} finally {
  await page.close();
}
