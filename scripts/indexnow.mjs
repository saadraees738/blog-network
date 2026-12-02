// Pings IndexNow (Bing, Yandex etc.) with every URL in the sitemap. Run after each deploy: node scripts/indexnow.mjs
const host = 'stackbrook.com';
const key = 'ea239d58e610ddd6595fa0649c3e86f2';
const xml = await (await fetch(`https://${host}/sitemap.xml`)).text();
const urlList = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
const r = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ host, key, keyLocation: `https://${host}/${key}.txt`, urlList }),
});
console.log('IndexNow', r.status, urlList.length, 'urls');
