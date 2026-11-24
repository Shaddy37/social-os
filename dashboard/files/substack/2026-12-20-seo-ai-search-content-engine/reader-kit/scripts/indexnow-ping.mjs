const host = process.env.SITE_HOST;
const key = process.env.INDEXNOW_KEY;
const urls = process.argv.slice(2);

if (!host || !key || urls.length === 0) {
  console.error('Usage: SITE_HOST=yoursite.com INDEXNOW_KEY=<key> node scripts/indexnow-ping.mjs <url1> [url2...]');
  process.exit(2);
}

const payload = {
  host,
  key,
  keyLocation: `https://${host}/${key}.txt`,
  urlList: urls
};

const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify(payload)
});

if (!res.ok) {
  console.error(`IndexNow error (${res.status}):`, await res.text());
  process.exit(1);
}
console.log(`IndexNow accepted ${urls.length} URL(s) -> HTTP ${res.status}`);
