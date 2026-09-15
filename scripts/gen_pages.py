import os

ROOT = "/Users/estrella/Desktop/estrella-portfolio"

NAV = '''<header class="site-header">
  <nav class="nav" aria-label="Primary">
    <a href="../index.html" class="nav-logo">Estrella <span>Uberetagoyena</span></a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
    </button>
    <div class="nav-links">
      <a href="../index.html#about">About</a>
      <a href="../index.html#expertise">Expertise</a>
      <a href="../index.html#work">Work</a>
      <a href="../index.html#skills">Skills</a>
      <a href="../index.html#education">Education</a>
      <a href="../index.html#contact">Contact</a>
      <a href="../docs/Estrella-Uberetagoyena-Resume.pdf" class="btn btn-secondary" target="_blank" rel="noopener">Résumé</a>
    </div>
  </nav>
  <div class="nav-scrim"></div>
</header>'''

FOOTER = '''<footer class="site-footer">
  <div class="container footer-row">
    <span>&copy; 2026 Estrella Uberetagoyena</span>
    <a href="mailto:uberetagoyenaestrella@gmail.com">uberetagoyenaestrella@gmail.com</a>
  </div>
</footer>

<div class="lightbox">
  <button class="lightbox-close" aria-label="Close image">
    <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6L6 18"/></svg>
  </button>
  <img src="" alt="">
  <p class="lightbox-cap"></p>
</div>

<script src="../js/main.js"></script>
</body>
</html>'''

PROJECTS = [
    {
        "slug": "mr-pampas",
        "brand": "Mr. Pampas Do Brasil",
        "role": "Marketing &amp; Public Relations Manager",
        "logo": "../img/mr-pampas/01_01.png",
        "industry": "Hospitality &amp; Restaurants",
        "location": "Cancún, México",
        "dates": "2015 – 2022",
        "overview": "Led marketing and public relations initiatives for a high-volume restaurant brand, supporting business growth through promotional campaigns, media relations, strategic partnerships, and special events. Collaborated with internal teams, vendors, media outlets, and community partners to strengthen brand awareness, attract new customers, and support seasonal promotions and key business initiatives.",
        "responsibilities": [
            "Planned and coordinated marketing campaigns for holidays, special events, and promotional initiatives.",
            "Developed strategic partnerships and cross-promotional agreements with local businesses and organizations.",
            "Organized and coordinated press conferences, media events, and promotional activations hosted at the restaurant.",
            "Managed relationships with media outlets and advertising vendors across print, radio, outdoor, and digital channels.",
            "Participated in advertising initiatives across print, radio, outdoor, and digital platforms.",
            "Prepared marketing budgets, vendor proposals, and campaign estimates.",
            "Negotiated pricing and services with vendors, sponsors, and external partners.",
            "Created customized event proposals and quotations for corporate and private clients hosting events at the restaurant.",
            "Reviewed and approved marketing materials and creative assets to ensure alignment with brand objectives and campaign goals.",
        ],
        "tags": ["Marketing Strategy", "Public Relations", "Media Relations", "Event Planning &amp; Promotion", "Partnership Development", "Advertising Coordination", "Vendor Negotiations", "Budget Administration", "Campaign Management"],
        "next": {"slug": "candelabro", "brand": "Candelabro"},
    },
    {
        "slug": "candelabro",
        "brand": "Candelabro",
        "role": "Marketing &amp; PR — Brand Growth",
        "logo": "../img/candelabro/01_01.jpeg",
        "industry": "Restaurant &amp; Nightlife",
        "location": None,
        "dates": None,
        "overview": "Led marketing and public relations efforts for Candelabro, a restaurant and nightlife concept, supporting brand growth through special events, strategic partnerships, media relations, and promotional activities. Managed marketing initiatives during key growth periods, including brand launch support, seasonal campaigns, event marketing, and public relations efforts.",
        "responsibilities": [
            "Planned and executed marketing campaigns for holidays, themed events, and special promotions.",
            "Led promotional efforts supporting the brand launch and ongoing business growth.",
            "Coordinated public relations and marketing initiatives to strengthen brand visibility and community awareness.",
            "Planned and promoted special events and customer engagement campaigns.",
            "Reviewed and approved marketing materials and creative assets developed by the design and social media departments.",
            "Oversaw social media strategy and promotional alignment with marketing objectives.",
            "Collaborated with internal teams to maintain consistent messaging across marketing and advertising efforts.",
            "Supported partnerships, sponsorship opportunities, and promotional activations.",
        ],
        "tags": ["Marketing Strategy", "Public Relations", "Brand Launch &amp; Growth", "Event Planning &amp; Promotion", "Campaign Management", "Social Media Strategy", "Hospitality Marketing"],
        "next": {"slug": "180pr", "brand": "180PR"},
    },
    {
        "slug": "180pr",
        "brand": "180PR",
        "role": "PR &amp; Administrative Coordinator",
        "logo": "../img/180pr/01_01.png",
        "industry": "Entertainment &amp; Talent PR",
        "location": "Miami, FL",
        "dates": "Jan 2025 – Present",
        "overview": "Supporting public relations and marketing initiatives for an entertainment-focused agency representing artists, musicians, and public figures. Contributing to agency visibility through social media management, website updates, media monitoring, and administrative coordination — helping showcase media coverage and support ongoing publicity efforts.",
        "responsibilities": [
            "Manage and maintain the agency's social media platforms, supporting brand visibility and audience engagement.",
            "Coordinate content scheduling and social media communications aligned with agency initiatives.",
            "Assist with website updates, content publishing, and digital presence support.",
            "Monitor press coverage and assist with the preparation of coverage reports and tracking summaries.",
            "Conduct industry research and maintain journalist and influencer databases across multiple sectors and international markets.",
            "Develop and update targeted media lists to support public relations campaigns and outreach initiatives.",
            "Research media contacts and publication opportunities aligned with client objectives and campaign strategies.",
            "Support day-to-day agency operations, coordinating marketing and communications activities.",
            "Support marketing efforts through Mailchimp campaigns and content coordination.",
        ],
        "tags": ["Social Media Management", "Public Relations Support", "Media Research", "Media Database Management", "Entertainment Marketing", "Website Management", "Media Monitoring &amp; Reporting"],
        "next": {"slug": "total-sport", "brand": "Total Sport"},
    },
    {
        "slug": "total-sport",
        "brand": "Total Sport",
        "role": "Marketing Coordinator — Brand Launch",
        "logo": "../img/total-sport/01_01.jpeg",
        "industry": "Fitness &amp; Wellness",
        "location": None,
        "dates": None,
        "overview": "Coordinated marketing activities for the launch of Total Sport, a fitness and wellness brand. Managed printed promotional materials and collaborated on social media campaigns designed to introduce the business to the local market during its opening phase.",
        "responsibilities": [
            "Managed the preparation and distribution of printed marketing materials for the grand opening campaign.",
            "Coordinated launch-related promotional activities across print and social media channels.",
            "Oversaw the development and organization of opening-related marketing materials and communications.",
            "Executed promotional efforts designed to introduce the business to the local community.",
            "Collaborated with ownership, internal teams, and social media partners to support launch marketing initiatives.",
        ],
        "tags": ["Brand Launch Marketing", "Marketing Coordination", "Promotional Campaigns", "Social Media Coordination", "Fitness Industry Marketing"],
        "next": {"slug": "casa-luma", "brand": "Casa Luma"},
    },
    {
        "slug": "casa-luma",
        "brand": "Casa Luma",
        "role": "Founder — Brand Development &amp; Website Management",
        "logo": "../img/casa-luma/01_01.png",
        "industry": "Floral &amp; Lifestyle / Entrepreneurship",
        "location": None,
        "dates": None,
        "note": "An independent brand-development &amp; website project rather than traditional employment — presented here as such.",
        "overview": "Founded Casa Luma, a floral business focused on creating elevated floral experiences through thoughtfully designed arrangements and a cohesive online presence. Led the creation of the visual identity, website structure, product organization, customer experience, and overall business strategy.",
        "responsibilities": [
            "Developed the brand concept, positioning, and visual identity.",
            "Planned, organized, and managed the company website, including navigation structure, product categories, and customer journey.",
            "Created and organized product collections based on occasions, floral styles, and customer needs.",
            "Created branding materials and digital assets aligned with the company's vision and aesthetic.",
            "Coordinated website content, product presentation, and user experience strategy.",
            "Managed project development from concept through launch preparation.",
            "Conducted market research and competitive analysis to refine positioning and identify market opportunities.",
        ],
        "tags": ["Brand Development", "Brand Strategy", "Website Management", "User Experience (UX)", "Product Organization", "Digital Marketing", "Entrepreneurship"],
        "next": {"slug": "mr-pampas", "brand": "Mr. Pampas Do Brasil"},
    },
]

def meta_item(label, value):
    if not value:
        return ""
    return f'''
          <div class="cs-meta-item">
            <span class="eyebrow">{label}</span>
            <p>{value}</p>
          </div>'''

for proj in PROJECTS:
    gallery_path = os.path.join(ROOT, "scripts", f"gallery_{proj['slug']}.html")
    with open(gallery_path) as f:
        gallery_html = f.read()

    resp_html = "\n".join(f"          <li>{r}</li>" for r in proj["responsibilities"])
    tags_html = "\n".join(f'          <span class="tag">{t}</span>' for t in proj["tags"])

    meta_html = meta_item("Industry", proj.get("industry"))
    meta_html += meta_item("Location", proj.get("location"))
    meta_html += meta_item("Dates", proj.get("dates"))
    if not proj.get("dates"):
        meta_html += meta_item("Dates", "To be confirmed")

    note_html = ""
    if proj.get("note"):
        note_html = f'''
        <div class="cs-note reveal" style="margin-top:2rem;padding:1rem 1.3rem;border-left:3px solid var(--blush);background:var(--cream-deep);font-size:0.88rem;color:var(--ink-soft);max-width:780px;">
          {proj["note"]}
        </div>'''

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{proj["brand"]} — Case Study | Estrella Uberetagoyena</title>
<meta name="description" content="{proj['brand']} case study: {proj['role'].replace('&amp;','&')} — marketing, public relations, and creative work by Estrella Uberetagoyena.">
<meta name="robots" content="index, follow">
<link rel="canonical" href="./{proj['slug']}.html">

<meta property="og:type" content="article">
<meta property="og:title" content="{proj['brand']} — Case Study | Estrella Uberetagoyena">
<meta property="og:description" content="{proj['role'].replace('&amp;','&')} for {proj['brand']}.">

<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🌿</text></svg>">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

{NAV}

<main id="main">

  <section class="cs-hero">
    <div class="container">
      <div class="cs-crumb">
        <a href="../index.html">Home</a><span>/</span><a href="../index.html#work">Work</a><span>/</span><span>{proj["brand"]}</span>
      </div>
      <div class="cs-hero-top">
        <div>
          <img class="cs-logo" src="{proj['logo']}" alt="{proj['brand']} logo" loading="lazy">
          <h1>{proj["brand"]}</h1>
          <p class="cs-hero-role">{proj["role"]}</p>
          <div class="cs-actions">
            <a href="../docs/{proj['slug']}-presentation.pdf" class="btn btn-ghost" target="_blank" rel="noopener">View Full Presentation (PDF) ↗</a>
          </div>
        </div>
        <div class="cs-meta">{meta_html}
        </div>
      </div>
      <div class="cs-tags">
{tags_html}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">Overview</span>
        <h2>The Project</h2>
      </div>
      <p class="cs-overview reveal">{proj["overview"]}</p>{note_html}
    </div>
  </section>

  <section class="section-alt">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">My Role</span>
        <h2>Responsibilities</h2>
      </div>
      <ul class="cs-resp-grid reveal">
{resp_html}
      </ul>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">Selected Work</span>
        <h2>Campaigns &amp; Materials</h2>
      </div>
{gallery_html}
    </div>
  </section>

  <section class="cs-next">
    <div class="container">
      <span class="eyebrow">Next Project</span>
      <a class="cs-next-link" href="{proj['next']['slug']}.html">
        {proj['next']['brand']}
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
      </a>
    </div>
  </section>

</main>

{FOOTER}
'''

    outpath = os.path.join(ROOT, "work", f"{proj['slug']}.html")
    with open(outpath, "w") as f:
        f.write(html)
    print("wrote", outpath)
