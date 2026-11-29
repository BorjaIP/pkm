---
title: A technical SEO and GEO prompt for a personal site
created: Sunday 29th November 2026 02:06
aliases:
  - prompt SEO técnico
  - GEO AEO prompt
  - entity SEO prompt
tags:
  - web
  - tools
---
- https://x.com/KevinNegocios/status/2119451939876335654
- Type: article
- Source: X · @KevinNegocios

---

# TL;DR

Kevin Negocios contrasts a novice SEO prompt with a real one: instead of asking an assistant to "improve the SEO" of a site, the working prompt names five exact changes (meta tags, a JSON-LD entity graph, `rel="me"`, heading structure, robots plus sitemap) and forbids touching the design.

# Key takeaways

1. **Give the agent file names, not goals.** "Improve my SEO" returns advice; "change these five things in these files, without touching the design" returns a diff.
2. **Declare the entity, not only the keywords.** A JSON-LD `@graph` linking `WebSite`, `ProfilePage` and `Person` by `@id` gives crawlers and answer engines something to attach the site to.
3. **Open the door to AI crawlers explicitly.** `GPTBot`, `OAI-SearchBot`, `PerplexityBot`, `ClaudeBot` and `Google-Extended` are opt-in: silence is ambiguous, an explicit `Allow: /` is not.
4. **Headings carry the outline.** One `h1`, sections as `h2`, items as `h3`; anything else is a font size pretending to be structure.
5. **Verify each claim with a command.** Canonical, `og:image`, JSON-LD validity, robots and sitemap are all greppable in the built output, so none of it needs to be taken on trust.

# Why the "serious" prompt works

The novice version hands the model the goal and lets it invent the means, so the output is a list of generic advice. The serious version hands it **five verifiable edits against named files**, with literals in hand: exact title, exact description, canonical URL, the graph as `@graph` with `@id` references, the allow-list of crawlers. There is nothing left to interpret, so the result can be checked line by line.

# The five moves

| # | Move | What it fixes |
|---|---|---|
| 1 | Static meta tags: `<html lang>`, title, description, canonical, Open Graph plus Twitter card | The page had no self-declared title, description or preview image, so every share and every SERP entry was invented by the crawler |
| 2 | JSON-LD entity graph: `WebSite`, `ProfilePage`, `Person`, `ProfessionalService` linked by `@id` | Machines had no entity to attach the site to; the graph names the person, the know-how and the services |
| 3 | `rel="me"` on social links, real anchors instead of `onClick` | Identity verification between the site and the profiles, and links that a crawler can follow |
| 4 | One `h1`, `h2` per section, `h3` per item | The outline states what the page is about; the original had headings chosen by font size |
| 5 | `robots.txt` with explicit AI crawlers plus `sitemap.xml` | Opt-in for `GPTBot`, `OAI-SearchBot`, `PerplexityBot`, `ClaudeBot`, `Google-Extended`, and a declared map of the site |

# The prompt

Verbatim from the first post in the thread (the image attachment), generalised only where the original named `index.html`:

```text
Necesito hacer una actualización de SEO Técnico, Entity SEO (Schema.org JSON-LD)
y optimización para motores de IA (GEO/AEO) en mi sitio <URL>. Aplica exactamente
las siguientes 5 modificaciones sin alterar el diseño ni los estilos actuales:

1. Limpieza y actualización de Meta Tags estáticos
   <html lang>, title, meta description, link canonical, og:site_name, og:type,
   og:url, og:title, og:description, twitter:card summary_large_image,
   twitter:site, twitter:creator, twitter:title, twitter:description.

2. Inyección del Grafo de Entidad JSON-LD (ProfilePage + Person + ProfessionalService)
   Un único <script type="application/ld+json"> con @graph y nodos enlazados por @id:
   WebSite, ProfilePage, Person (name, alternateName, jobTitle, url, description,
   knowsAbout, sameAs, subjectOf), ProfessionalService (founder, areaServed,
   hasOfferCatalog).

3. rel="me" y enlaces rastreables en la sección de redes
   <a href="..." rel="me noopener noreferrer" target="_blank" aria-label="...">.

4. Estructura semántica de encabezados
   Un solo <h1> en la página; secciones principales como <h2> dentro de
   <section>/<main>; títulos de servicios y casos como <h3>.

5. robots.txt y sitemap.xml
   Permitir explícitamente a *, Googlebot, Google-Extended, GPTBot,
   OAI-SearchBot, PerplexityBot y ClaudeBot (Allow: /), con la línea
   Sitemap: <URL>/sitemap.xml.
```

# The "indio" part

The operative lesson is about **what the agent is given**: file names, exact strings, forbidden side effects ("sin alterar el diseño") and a countable list of results. A prompt that asks for a quality instead of a change produces advice; a prompt that asks for five edits produces a diff.

# Caveats

- The thread promises a guide; the link goes to the site root and there is no public article. The guide is a 24-page PDF sold on Gumroad for $10, and its content is not readable without buying, so this note keeps only the prompt from the post image.
- The second image is just the site's digital-store section, not SEO material.
- The original targets a single-page React app. On a static site generator the same five moves become a template plus a robots template, and the sitemap is usually generated, so point 5 collapses to "declare the crawlers and reference the sitemap".

# When to use

1. Auditing a personal site that ranks for its own name but nothing else.
2. Making a site legible to answer engines (ChatGPT, Perplexity, AI summaries) rather than only to classic crawlers.
3. Turning vague SEO work into a reviewable diff.

---

Related: [[Hugo]] · [[GPRM GitHub Profile Readme Maker]]