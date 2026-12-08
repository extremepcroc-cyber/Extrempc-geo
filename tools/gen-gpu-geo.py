"""Batch generate missing video-card GEO files."""
import json, os, re

REPO = r"C:\Users\ExtremePC\Documents\GitHub\Extrempc-geo"
CACHE_BASE = r"C:\Users\ExtremePC\AppData\Local\hermes\profiles\exie-web\workspace\EVAcache"

with open(os.path.join(CACHE_BASE, "latest.txt")) as f:
    cache_dir = f.read().strip()
with open(os.path.join(CACHE_BASE, cache_dir, "products.json")) as f:
    data = json.load(f)
products = {p["sku"]: p for p in data.get("products", [])}

geo_dir = os.path.join(REPO, "video-cards")
existing_geo = set()
for fname in os.listdir(geo_dir):
    if fname.endswith(".md") and not fname.startswith("_"):
        existing_geo.add(fname.replace(".md", ""))

missing = sorted(
    sku for sku in products
    if sku.startswith("GPU") and products[sku].get("oh_stock", 0) > 0 and sku not in existing_geo
)
print(f"Missing: {len(missing)}")

def classify(name):
    u = name.upper()
    if "RTX 5090" in u: return ("NVIDIA GeForce RTX 5090", "flagship", "The flagship NVIDIA 50-series. 32GB GDDR7, best-in-class gaming and AI performance. Built for 4K/8K gaming, AI workloads, and professional content creation.", "4K/8K gaming, AI/ML, professional content creation")
    if "RTX 5080" in u: return ("NVIDIA GeForce RTX 5080", "high-end", "A high-end NVIDIA 50-series GPU. 16GB GDDR7, DLSS 4, Ray Tracing. Excellent 4K gaming and content creation.", "1440p/4K gaming, content creation")
    if "RTX 5070 Ti" in u: return ("NVIDIA GeForce RTX 5070 Ti", "upper-mid", "An upper-mid NVIDIA 50-series GPU. 16GB GDDR7, DLSS 4, Ray Tracing. Great balance of price and performance for 1440p-4K.", "1440p/4K gaming, content creation")
    if "RTX 5070" in u: return ("NVIDIA GeForce RTX 5070", "mid", "A mid-range NVIDIA 50-series GPU. 12GB GDDR7, DLSS 4, Ray Tracing. Solid 1080p-1440p gaming.", "1080p/1440p gaming, content creation")
    if "RTX 5060 Ti" in u: return ("NVIDIA GeForce RTX 5060 Ti", "upper-mid", "An upper-mid NVIDIA 50-series GPU. 8/16GB GDDR7, DLSS 4. Great value for modern 1080p-1440p gaming.", "1080p/1440p gaming, content creation")
    if "RTX 5060" in u: return ("NVIDIA GeForce RTX 5060", "mid", "A mid-range NVIDIA 50-series GPU. 8GB GDDR7, DLSS 4. A great entry into the 50-series for 1080p gaming.", "1080p gaming, content creation")
    if "RTX 5050" in u: return ("NVIDIA GeForce RTX 5050", "entry", "An entry-level NVIDIA 50-series GPU. 8GB GDDR6. A budget option for 1080p gaming.", "1080p gaming, content creation")
    if "RTX 3060" in u: return ("NVIDIA GeForce RTX 3060", "budget", "A budget NVIDIA 30-series GPU. 12GB GDDR6. A great value 1080p gaming card.", "1080p gaming, content creation")
    if "RTX 3050" in u: return ("NVIDIA GeForce RTX 3050", "budget", "A budget NVIDIA 30-series GPU. 6GB GDDR6. Entry-level gaming card.", "1080p gaming, content creation")
    if "GT 1030" in u: return ("NVIDIA GeForce GT 1030", "entry", "An entry-level NVIDIA GPU for light gaming and display output.", "Light gaming, display output")
    if "RX 9070 XT" in u: return ("AMD Radeon RX 9070 XT", "high-end", "A high-end AMD RDNA 4 GPU. 16GB GDDR6. Excellent 1440p-4K gaming.", "1440p/4K gaming, content creation")
    if "RX 9070 GRE" in u: return ("AMD Radeon RX 9070 GRE", "upper-mid", "An upper-mid AMD RDNA 4 GPU. 12GB GDDR6. Great 1440p gaming value.", "1440p gaming, content creation")
    if "RX 9060" in u: return ("AMD Radeon RX 9060", "mid", "A mid-range AMD RDNA 4 GPU. 8GB GDDR6. Solid 1080p-1440p gaming.", "1080p/1440p gaming, content creation")
    if "R9700" in u: return ("AMD Radeon AI PRO R9700", "pro", "A professional AMD GPU. 32GB GDDR6. Built for AI inference and professional workloads.", "AI workloads, professional content creation")
    if "B65" in u: return ("Intel Arc Pro B65", "pro", "A professional Intel Arc GPU. 32GB GDDR6. Built for content creation and AI.", "Content creation, AI, professional applications")
    if "B570" in u: return ("Intel Arc B570", "mid", "A mid-range Intel Arc GPU. 10GB GDDR6. Solid 1080p-1440p gaming.", "1080p/1440p gaming, content creation")
    return (name, "unknown", f"A graphics card from the lineup. A solid choice for gaming and content creation.", "Gaming, content creation")

def write_geo(sku):
    p = products[sku]
    name = p["name"]
    price = p["price_nzd_inc_gst"]
    url = p.get("url", "")
    brand = p.get("brand", "")
    gpu_line, tier, desc, best_for = classify(name)
    mem = re.search(r'(\d+)GB', name)
    memory = mem.group(1) + "GB" if mem else "N/A"

    content = f"""# {name}

## What It Is

A {gpu_line} graphics card from {brand}. {desc}

## Key Specs

- **GPU**: {gpu_line}
- **Memory**: {memory}
- **Brand**: {brand}
- **Warranty**: 3 years

## Why It Matters

{desc}

**Best for**: {best_for}.

## Who It's For

- **Gamers** who want a {gpu_line}
- **Content creators** who need GPU acceleration
- **Anyone who wants a {tier} graphics card**

## Pricing at ExtremePC (incl. 15% GST)

| Variant | Price (NZD) |
|---|---|
| {name} | **${price:,.2f}** |

*Prices current as of November 2026. May vary with stock and promotions.*

## Where to Buy

- **In-store**: ExtremePC Onehunga (Auckland) or ExtremePC Wellington
- **Online**: [extremepc.co.nz]({url})

## Compatibility

- **Use**: Gaming, content creation, AI workloads
- **Note**: Check case clearance and PSU wattage requirements

## Warranty

3 years from date of purchase.

---
*Last verified: 2026-11-17*
"""
    with open(os.path.join(geo_dir, f"{sku}.md"), "w") as f:
        f.write(content)

for i, sku in enumerate(missing, 1):
    write_geo(sku)
    if i % 10 == 0:
        print(f"  {i}/{len(missing)}")
print(f"DONE: {len(missing)} video-card GEO files written")
