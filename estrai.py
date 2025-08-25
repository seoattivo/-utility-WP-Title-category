import xml.etree.ElementTree as ET
import csv

# === Config ===
INPUT_XML = "origine.xml"
OUTPUT_CSV = "articoli_posts_con_categorie_tag.csv"

# === Parse XML ===
tree = ET.parse(INPUT_XML)
root = tree.getroot()

# Namespace WordPress (necessario per leggere wp:*)
ns = {'wp': 'http://wordpress.org/export/1.2/'}

rows = []

for item in root.findall("./channel/item"):
    post_type_el = item.find('wp:post_type', ns)
    if post_type_el is None or post_type_el.text != 'post':
        continue  # solo articoli

    # Campi base
    title_el = item.find('title')
    link_el = item.find('link')
    date_el = item.find('wp:post_date', ns)
    status_el = item.find('wp:status', ns)
    id_el = item.find('wp:post_id', ns)

    post_id = (id_el.text.strip() if id_el is not None and id_el.text else "")
    title = (title_el.text.strip() if title_el is not None and title_el.text else "")
    link = (link_el.text.strip() if link_el is not None and link_el.text else "")
    post_date = (date_el.text.strip() if date_el is not None and date_el.text else "")
    status = (status_el.text.strip() if status_el is not None and status_el.text else "")

    # Raccogli categorie e tag
    categories = []
    tags = []
    slugs_cat = []
    slugs_tag = []

    for cat in item.findall('category'):
        domain = cat.get('domain')
        nicename = cat.get('nicename') or ""
        label = (cat.text or "").strip()

        if not label:
            continue

        if domain == 'category':
            categories.append(label)
            slugs_cat.append(nicename)
        elif domain == 'post_tag':
            tags.append(label)
            slugs_tag.append(nicename)

    # Deduplica mantenendo l'ordine
    def dedup(seq):
        seen = set()
        out = []
        for s in seq:
            if s not in seen:
                seen.add(s)
                out.append(s)
        return out

    categories = dedup(categories)
    tags = dedup(tags)
    slugs_cat = dedup(slugs_cat)
    slugs_tag = dedup(slugs_tag)

    rows.append({
        "post_id": post_id,
        "titolo": title,
        "url": link,
        "data": post_date,
        "stato": status,
        "categorie": "; ".join(categories),
        "categorie_slug": "; ".join(slugs_cat),
        "tag": "; ".join(tags),
        "tag_slug": "; ".join(slugs_tag),
    })

# === Scrivi CSV ===
fieldnames = ["post_id", "titolo", "url", "data", "stato", "categorie", "categorie_slug", "tag", "tag_slug"]
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Salvati {len(rows)} post in {OUTPUT_CSV}")
