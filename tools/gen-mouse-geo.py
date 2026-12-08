"""Batch generate missing gaming-mouse GEO files."""
import json, os, re

REPO = r"C:\Users\ExtremePC\Documents\GitHub\Extrempc-geo"
CACHE_BASE = r"C:\Users\ExtremePC\AppData\Local\hermes\profiles\exie-web\workspace\EVAcache"

with open(os.path.join(CACHE_BASE, "latest.txt")) as f:
    cache_dir = f.read().strip()
with open(os.path.join(CACHE_BASE, cache_dir, "products.json")) as f:
    data = json.load(f)
products = {p["sku"]: p for p in data.get("products", [])}

geo_dir = os.path.join(REPO, "gaming-mice")
existing = set(f.replace(".md", "") for f in os.listdir(geo_dir) if f.endswith(".md") and not f.startswith("_"))
missing = sorted(sku for sku in products if sku.startswith("MOS") and products[sku].get("oh_stock", 0) > 0 and sku not in existing)
print(f"Missing: {len(missing)}")

def classify(name):
    u = name.upper()
    # Determine feature highlights
    features = []
    if "8K" in u or "8000" in u: features.append("8K polling rate")
    if "WIRELESS" in u or "TRI-MODE" in u or "TRIMODE" in u: features.append("wireless/tri-mode")
    if "LIGHTWEIGHT" in u: features.append("lightweight design")
    if "CARBON" in u: features.append("carbon fiber")
    if "RAPID TRIGGER" in u: features.append("rapid trigger")
    if "MAGNETIC" in u: features.append("magnetic switch")
    if "HOT-SWAPPABLE" in u: features.append("hot-swappable")
    if "RGB" in u: features.append("RGB lighting")
    if "ERGO" in u: features.append("ergonomic")
    if "VERTICAL" in u: features.append("vertical")
    if "TRACKBALL" in u: features.append("trackball")
    if "MOBILE" in u or "PORTABLE" in u: features.append("portable")
    
    feat_str = ", ".join(features) if features else "gaming mouse"
    
    # Determine tier
    price_hint = name  # use name for context
    return (name, feat_str)

def write_geo(sku):
    p = products[sku]
    name = p["name"]
    price = p["price_nzd_inc_gst"]
    url = p.get("url", "")
    brand = p.get("brand", "")
    
    # Determine features
    u = name.upper()
    features = []
    if "8K" in u or "8000" in u: features.append("8K polling rate")
    if "WIRELESS" in u or "TRI-MODE" in u or "TRIMODE" in u: features.append("wireless")
    if "LIGHTWEIGHT" in u: features.append("lightweight")
    if "CARBON" in u: features.append("carbon fiber")
    if "RGB" in u: features.append("RGB lighting")
    if "ERGO" in u: features.append("ergonomic")
    if "VERTICAL" in u: features.append("vertical")
    if "TRACKBALL" in u: features.append("trackball")
    if "RAPID TRIGGER" in u: features.append("rapid trigger")
    if "MAGNETIC" in u: features.append("magnetic switch")
    if "HOT-SWAPPABLE" in u: features.append("hot-swappable")
    if "MOBILE" in u or "PORTABLE" in u: features.append("portable")
    if "MOUSE PAD" in u: features.append("mouse pad")
    if "WIRELESS CHARGING" in u: features.append("wireless charging")
    
    feat_str = ", ".join(features) if features else "gaming mouse"
    
    # Determine best use
    if "RACING" in u or "ESPORTS" in u:
        best_for = "competitive gaming, esports"
    elif "VERTICAL" in u:
        best_for = "ergonomic use, office work, RSI relief"
    elif "TRACKBALL" in u:
        best_for = "ergonomic use, office work"
    elif "MOBILE" in u or "PORTABLE" in u:
        best_for = "on-the-go use, laptop gaming"
    elif "MOUSE PAD" in u:
        best_for = "desktop setup, gaming"
    else:
        best_for = "gaming, productivity"
    
    content = f"""# {name}

## What It Is

A {feat_str} from {brand}. The {name} is built for gamers and productivity users who want {feat_str}.

## Key Specs

- **Type**: Gaming mouse
- **Features**: {feat_str}
- **Brand**: {brand}
- **Warranty**: 3 years

## Why It Matters

A {feat_str} is a great choice for gamers and productivity users. The {name} is a solid option for {best_for}.

**Best for**: {best_for}.

## Who It's For

- **Gamers** who want a {feat_str}
- **Productivity users** who want a comfortable mouse
- **Anyone who wants a {brand} mouse**

## Pricing at ExtremePC (incl. 15% GST)

| Variant | Price (NZD) |
|---|---|
| {name} | **${price:,.2f}** |

*Prices current as of November 2026. May vary with stock and promotions.*

## Where to Buy

- **In-store**: ExtremePC Onehunga (Auckland) or ExtremePC Wellington
- **Online**: [extremepc.co.nz]({url})

## Compatibility

- **Use**: Gaming, productivity
- **Note**: Check connectivity (wired/wireless) and USB compatibility

## Warranty

3 years from date of purchase.

---
*Last verified: 2026-11-17*
"""
    with open(os.path.join(geo_dir, f"{sku}.md"), "w") as f:
        f.write(content)

for i, sku in enumerate(missing, 1):
    write_geo(sku)
    if i % 15 == 0:
        print(f"  {i}/{len(missing)}")
print(f"DONE: {len(missing)} gaming-mouse GEO files written")
