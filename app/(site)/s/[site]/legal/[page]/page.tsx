import { notFound } from 'next/navigation';
import type { Metadata } from 'next';
import { siteById, sites } from '../../../../../../sites.config';
import { legalPages, legalSlugs } from '../../../../../../lib/legal';

export const dynamicParams = false;

export function generateStaticParams() {
  return sites.flatMap((s) => legalSlugs.map((page) => ({ site: s.id, page })));
}

export async function generateMetadata({ params }: { params: Promise<{ site: string; page: string }> }): Promise<Metadata> {
  const { site: id, page } = await params;
  const site = siteById(id);
  const doc = site ? (legalPages(site) as any)[page] : null;
  if (!site || !doc) return {};
  const first = String(doc.body[0]);
  const description = (first.length > 150 ? first.slice(0, 150).replace(/\s+\S*$/, '') + '…' : first);
  const host = site.domains.find((d) => d !== 'localhost') ?? site.domains[0];
  const url = `https://${host}/legal/${page}`;
  const title = doc.title.includes(site.name) ? doc.title : `${doc.title} | ${site.name}`;
  return {
    title: { absolute: title },
    description,
    alternates: { canonical: url },
    openGraph: { type: 'website', siteName: site.name, title, description, url },
    twitter: { card: 'summary', title, description },
  };
}

export default async function Legal({ params }: { params: Promise<{ site: string; page: string }> }) {
  const { site: id, page } = await params;
  const site = siteById(id);
  if (!site) notFound();
  const doc = (legalPages(site) as any)[page];
  if (!doc) notFound();
  return (
    <div className="narrow">
      <h1>{doc.title}</h1>
      {doc.body.map((t: string, i: number) => (
        <p key={i}>{t}</p>
      ))}
    </div>
  );
}
