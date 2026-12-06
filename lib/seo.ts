// Search-result friendly versions of a post's title and description. The page H1 keeps the full title.
export function seoTitle(title: string, max = 60): string {
  const t = (title ?? '').trim();
  if (t.length <= max) return t;
  const head = t.split(':')[0].trim();
  if (head.length >= 14 && head.length <= max) return head;
  const cut = t.slice(0, max - 1);
  const sp = cut.lastIndexOf(' ');
  return (sp > 30 ? cut.slice(0, sp) : cut).replace(/[\s,:;-]+$/, '');
}

export function seoDesc(desc: string, max = 160): string {
  const d = (desc ?? '').trim();
  if (d.length <= max) return d;
  const cut = d.slice(0, max);
  const stop = Math.max(cut.lastIndexOf('. '), cut.lastIndexOf('? '));
  if (stop >= 90) return cut.slice(0, stop + 1);
  const sp = cut.slice(0, max - 1).lastIndexOf(' ');
  return cut.slice(0, sp).replace(/[\s,:;-]+$/, '') + '…';
}
