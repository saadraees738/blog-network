import { siteById } from '../../../../../sites.config';
import { getPublishedPosts } from '../../../../../lib/content';

export const dynamic = 'force-static';
export function generateStaticParams() {
  return [{ site: 'site1' }];
}
const esc = (s: string) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

export async function GET(_: Request, { params }: { params: Promise<{ site: string }> }) {
  const site = siteById((await params).site);
  if (!site) return new Response('Not found', { status: 404 });
  const base = `https://${site.domains.find((d) => d !== 'localhost') ?? 'localhost'}`;
  const posts = (await getPublishedPosts(site.id)).slice(0, 50);
  const items = posts
    .map(
      (p: any) =>
        `<item><title>${esc(p.title)}</title><link>${base}/posts/${p.slug}</link><guid isPermaLink="true">${base}/posts/${p.slug}</guid>${
          p.publishDate ? `<pubDate>${new Date(p.publishDate).toUTCString()}</pubDate>` : ''
        }<description>${esc(p.description)}</description></item>`,
    )
    .join('\n');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>${esc(site.name)}</title><link>${base}/</link><description>${esc(site.tagline)}</description><language>en</language>\n${items}\n</channel></rss>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
}
