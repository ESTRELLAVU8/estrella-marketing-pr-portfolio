import json, os, html

ROOT = "/Users/estrella/Desktop/estrella-portfolio"
manifest = json.load(open(os.path.join(ROOT, "img/manifest.json")))

# (slug, [pages], title, category)  category: "photo" | "contain"
PLAN = {
    "mr-pampas": [
        ([2], "Marketing Highlights", "photo"),
        ([3], "Press Conferences", "photo"),
        ([4,5], "Special Events", "photo"),
        ([6,7], "Brand Activations", "photo"),
        ([8], "Billboards", "contain"),
        ([9,10], "Print Advertisements, Magazine Features &amp; Newspaper Coverage", "contain"),
        ([11,12], "Print Promotional Marketing Materials", "contain"),
        ([13,14], "Sponsorships, Partnerships &amp; Business Collaboration", "contain"),
        ([15], "Social Media Engagement, Activations &amp; Giveaways", "contain"),
    ],
    "candelabro": [
        ([2], "Special Events", "photo"),
        ([3], "Print Advertisements — Marketing Campaign", "contain"),
        ([4], "Billboards", "contain"),
        ([5], "Social Media Graphics — Interactive Campaigns &amp; Promotions", "contain"),
    ],
    "180pr": [
        ([2], "Website Design, Updates &amp; Content Support", "contain"),
        ([3,4], "Social Media Management — Posts &amp; Stories", "contain"),
        ([5], "Media Coverage Highlights", "contain"),
        ([6], "Coverage Reports &amp; Media Database", "contain"),
    ],
    "total-sport": [
        ([2], "Marketing Highlights — Brand Launch", "photo"),
    ],
    "casa-luma": [
        ([2], "Brand &amp; Website Highlights", "photo"),
        ([3,4], "Website Homepage — Desktop", "contain"),
        ([5], "Website — Mobile Experience", "contain"),
        ([6], "Floral Brand Concept Development", "photo"),
        ([7], "Product Categorization Strategy", "contain"),
    ],
}

CAPTIONS = {
    "mr-pampas": "Mr. Pampas Do Brasil",
    "candelabro": "Candelabro",
    "180pr": "180PR",
    "total-sport": "Total Sport",
    "casa-luma": "Casa Luma",
}

def layout_class(n):
    if n == 1: return "gallery-feature"
    if n == 2: return "gallery-2"
    return "gallery-3"

def build_block(slug, pages, title, category):
    page_map = {p["page"]: p for p in manifest[slug]}
    images = []
    for pno in pages:
        if pno in page_map:
            images.extend(page_map[pno]["images"])
    n = len(images)
    if n == 0:
        return "", 0
    cls = layout_class(n)
    extra = " gallery-contain" if category == "contain" else ""
    brand = CAPTIONS[slug]
    figs = []
    for i, im in enumerate(images, 1):
        cap = f"{title.replace('&amp;', '&')} — {brand} ({i}/{n})" if n > 1 else f"{title.replace('&amp;', '&')} — {brand}"
        cap_esc = html.escape(cap)
        figs.append(
            f'          <figure><img src="../img/{im["file"]}" data-full="../img/{im["file"]}" '
            f'loading="lazy" width="{im["w"]}" height="{im["h"]}" alt="{cap_esc}">'
            f'<figcaption>{cap_esc}</figcaption></figure>'
        )
    figs_html = "\n".join(figs)
    block = f'''      <div class="cs-gallery-block reveal">
        <div class="cs-gallery-head">
          <h3>{title}</h3>
          <span>{n} image{"s" if n != 1 else ""}</span>
        </div>
        <div class="gallery {cls}{extra}">
{figs_html}
        </div>
      </div>'''
    return block, n

for slug, blocks in PLAN.items():
    out = []
    total = 0
    for pages, title, category in blocks:
        block_html, n = build_block(slug, pages, title, category)
        if block_html:
            out.append(block_html)
            total += n
    full = "\n\n".join(out)
    outpath = os.path.join(ROOT, "scripts", f"gallery_{slug}.html")
    with open(outpath, "w") as f:
        f.write(full)
    print(slug, "-> total images placed:", total)
