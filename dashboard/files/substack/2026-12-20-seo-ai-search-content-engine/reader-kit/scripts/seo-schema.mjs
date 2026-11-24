import fs from 'node:fs';

export function buildJsonLdGraph({ site, author, guide }) {
  const base = site.url.replace(/\/$/, '');
  const pageUrl = `${base}/guides/${guide.slug}`;
  const graph = [
    {
      '@type': 'Organization',
      '@id': `${base}#org`,
      name: site.name,
      url: base,
      logo: { '@type': 'ImageObject', url: site.logoUrl }
    },
    {
      '@type': 'Person',
      '@id': `${base}#author`,
      name: author.name,
      url: author.url,
      sameAs: author.sameAs || []
    },
    {
      '@type': 'BreadcrumbList',
      '@id': `${pageUrl}#breadcrumbs`,
      itemListElement: [
        { '@type': 'ListItem', position: 1, name: 'Home', item: base },
        { '@type': 'ListItem', position: 2, name: 'Guides', item: `${base}/guides` },
        { '@type': 'ListItem', position: 3, name: guide.title, item: pageUrl }
      ]
    },
    {
      '@type': 'Article',
      '@id': `${pageUrl}#article`,
      headline: guide.title,
      description: guide.metaDescription,
      image: guide.coverImageUrl,
      datePublished: guide.datePublished,
      dateModified: guide.dateModified,
      mainEntityOfPage: pageUrl,
      author: { '@id': `${base}#author` },
      publisher: { '@id': `${base}#org` }
    }
  ];

  if (Array.isArray(guide.faqs) && guide.faqs.length >= 3) {
    graph.push({
      '@type': 'FAQPage',
      '@id': `${pageUrl}#faq`,
      mainEntity: guide.faqs.map((item) => ({
        '@type': 'Question',
        name: item.question,
        acceptedAnswer: { '@type': 'Answer', text: item.answer }
      }))
    });
  }

  const safeJson = JSON.stringify({ '@context': 'https://schema.org', '@graph': graph })
    .replace(/</g, '\\u003c');
  return `<script type="application/ld+json">${safeJson}</script>`;
}

if (process.argv[1] && process.argv[1].endsWith('seo-schema.mjs') && process.argv[2]) {
  const guide = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const tag = buildJsonLdGraph({
    site: { name: 'Your Site', url: 'https://example.com', logoUrl: 'https://example.com/logo.png' },
    author: { name: 'Your Name', url: 'https://example.com/about', sameAs: [] },
    guide
  });
  console.log(tag);
}
