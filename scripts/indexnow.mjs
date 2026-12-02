// IndexNow ping (Bing, Yandex and others). Runs automatically after each production build (postbuild).
// Manual: node scripts/indexnow.mjs [url ...]. With no args it submits posts published in the last 2 days.
import fs from 'node:fs';
const host = 'stackbrook.com';
const key = 'ea239d58e610ddd6595fa0649c3e86f2';
try {
  let urlList = process.argv.slice(2);
  if (!urlList.length) {
    if (process.env.VERCEL && process.env.VERCEL_ENV !== 'production') process.exit(0);
    const dir = 'content/site1/posts';
    const cutoff = Date.now() - 2 * 864e5;
    urlList = ['https://' + host + '/'];
    for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.mdoc'))) {
      const t = fs.readFileSync(`${dir}/${f}`, 'utf8').slice(0, 3000);
      const d = t.match(/^publishDate:\s*'?([\d-]+)/m)?.[1];
      if (/^status:\s*published/m.test(t) && d && new Date(d).getTime() >= cutoff) urlList.push(`https://${host}/posts/${f.replace(/\.mdoc$/, '')}`);
    }
  }
  const r = await fetch('https://api.indexnow.org/indexnow', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ host, key, keyLocation: `https://${host}/${key}.txt`, urlList }),
  });
  console.log('IndexNow', r.status, urlList.length, 'urls');
} catch (e) {
  console.log('IndexNow skipped:', e.message);
}
