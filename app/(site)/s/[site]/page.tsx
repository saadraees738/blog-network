import { notFound } from 'next/navigation';
import type { Metadata } from 'next';
import { siteById } from '../../../../sites.config';
import { getPublishedPosts, imageUrl, siteBaseUrl } from '../../../../lib/content';

export const dynamic = 'force-static';

export async function generateMetadata({ params }: { params: Promise<{ site: string }> }): Promise<Metadata> {
  const site = siteById((await params).site);
  if (!site) return {};
  return {
    metadataBase: new URL(siteBaseUrl(site.domains)),
    title: `${site.name}: ${site.tagline}`,
    description: site.tagline,
    alternates: { canonical: '/' },
    openGraph: { type: 'website', siteName: site.name, title: `${site.name}: ${site.tagline}`, description: site.tagline, url: '/' },
  };
}

export default async function Home({ params }: { params: Promise<{ site: string }> }) {
  const site = siteById((await params).site);
  if (!site) notFound();
  const posts = await getPublishedPosts(site.id);
  const counts = new Map<string, { n: string; c: number }>();
  for (const p of posts) {
    if (!p.category) continue;
    const k = p.category.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    counts.set(k, { n: p.category, c: (counts.get(k)?.c ?? 0) + 1 });
  }
  const topics = [...counts.entries()].filter(([, v]) => v.c >= 3).sort((a, b) => b[1].c - a[1].c).map(([k, v]) => [k, v.n] as [string, string]);
  const base = siteBaseUrl(site.domains);
  const ld = [
    { '@context': 'https://schema.org', '@type': 'WebSite', name: site.name, url: base, description: site.tagline },
    { '@context': 'https://schema.org', '@type': 'Organization', name: site.name, url: base, logo: `${base}/icon.png` },
  ];
  return (
    <div className="wrap">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      <h1>{site.tagline}</h1>
      {topics.length > 0 && (
        <p className="meta">
          Browse by topic:{' '}
          {topics.map(([k, n], i) => (
            <span key={k}>{i > 0 ? ' · ' : ''}<a href={`/topics/${k}`}>{n}</a></span>
          ))}
        </p>
      )}
      <p className="meta">Every article lists its sources and the date we last verified the facts.</p>
      {posts.length === 0 ? (
        <p className="empty">First articles are on the way.</p>
      ) : (
        <div className="grid">
          {posts.map((p: any) => (
            <a key={p.slug} className="card" href={`/posts/${p.slug}`}>
              <img src={imageUrl(site.id, p.heroImage)} alt={p.heroAlt} loading="lazy" />
              <div className="body">
                {p.category ? <span className="badge">{p.category}</span> : null}
                <h3>{p.title}</h3>
                <p className="meta">{p.description}</p>
              </div>
            </a>
          ))}
        </div>
      )}
    </div>
  );
}
