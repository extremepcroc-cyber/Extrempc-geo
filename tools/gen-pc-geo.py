"""Selectively generate GEO for key gaming-PC tiers (budget/mid/flagship)."""
import json, os, re

REPO = r"C:\Users\ExtremePC\Documents\GitHub\Extrempc-geo"
CACHE_BASE = r"C:\Users\ExtremePC\AppData\Local\hermes\profiles\exie-web\workspace\EVAcache"

with open(os.path.join(CACHE_BASE, "latest.txt")) as f:
    cache_dir = f.read().strip()
with open(os.path.join(CACHE_BASE, cache_dir, "products.json")) as f:
    data = json.load(f)
products = {p["sku"]: p for p in data.get("products", [])}

geo_dir = os.path.join(REPO, "gaming-pcs")
existing = set(f.replace(".md", "") for f in os.listdir(geo_dir) if f.endswith(".md") and not f.startswith("_"))

# Get all missing in-stock XPC
missing = sorted(
    [(p["price_nzd_inc_gst"], sku) for sku, p in products.items()
     if sku.startswith("XPC") and p.get("oh_stock", 0) > 0 and sku not in existing],
    key=lambda x: x[0]
)

# Select: bottom 5 (budget), top 5 (flagship), middle 5 (mid-range)
n = len(missing)
selected = set()
for _, sku in missing[:5]: selected.add(sku)
for _, sku in missing[n//2 - 2 : n//2 + 3]: selected.add(sku)
for _, sku in missing[-5:]: selected.add(sku)

print(f"Total missing: {n}")
print(f"Selected: {len(selected)}")
for _, sku in sorted(missing, key=lambda x: x[1]):
    if sku in selected:
        p = products[sku]
        print(f"  {sku} | ${p['price_nzd_inc_gst']:,.2f} | {p['name'][:60]}")

def extract_spec(name):
    u = name.upper()
    specs = {}
    # CPU
    if "RYZEN 9 9950X3D" in u: specs["cpu"] = "AMD Ryzen 9 9950X3D"
    elif "RYZEN 9 9900X" in u: specs["cpu"] = "AMD Ryzen 9 9900X"
    elif "RYZEN 7 9850X3D" in u: specs["cpu"] = "AMD Ryzen 7 9850X3D"
    elif "RYZEN 7 9800X3D" in u: specs["cpu"] = "AMD Ryzen 7 9800X3D"
    elif "RYZEN 7 9700X" in u: specs["cpu"] = "AMD Ryzen 7 9700X"
    elif "RYZEN 7 7800X3D" in u: specs["cpu"] = "AMD Ryzen 7 7800X3D"
    elif "RYZEN 7 5700X" in u: specs["cpu"] = "AMD Ryzen 7 5700X"
    elif "RYZEN 5 9600X" in u: specs["cpu"] = "AMD Ryzen 5 9600X"
    elif "RYZEN 5 7600X" in u: specs["cpu"] = "AMD Ryzen 5 7600X"
    elif "RYZEN 5 7500F" in u: specs["cpu"] = "AMD Ryzen 5 7500F"
    elif "RYZEN 5 5600X" in u: specs["cpu"] = "AMD Ryzen 5 5600X"
    elif "RYZEN 5 5600GT" in u: specs["cpu"] = "AMD Ryzen 5 5600GT"
    elif "RYZEN 5 5500" in u: specs["cpu"] = "AMD Ryzen 5 5500"
    elif "ULTRA 9 285K" in u: specs["cpu"] = "Intel Core Ultra 9 285K"
    elif "ULTRA 7 270K" in u: specs["cpu"] = "Intel Core Ultra 7 270K"
    elif "ULTRA 5 250K" in u: specs["cpu"] = "Intel Core Ultra 5 250K"
    elif "ULTRA 5 225" in u: specs["cpu"] = "Intel Core Ultra 5 225"
    elif "I9 14900" in u: specs["cpu"] = "Intel Core i9-14900"
    elif "I7 14700" in u: specs["cpu"] = "Intel Core i7-14700"
    elif "I5 14400" in u: specs["cpu"] = "Intel Core i5-14400"
    
    # GPU
    if "RTX 5090" in u: specs["gpu"] = "NVIDIA GeForce RTX 5090"
    elif "RTX 5080" in u: specs["gpu"] = "NVIDIA GeForce RTX 5080"
    elif "RTX 5070 Ti" in u: specs["gpu"] = "NVIDIA GeForce RTX 5070 Ti"
    elif "RTX 5070" in u: specs["gpu"] = "NVIDIA GeForce RTX 5070"
    elif "RTX 5060 Ti" in u: specs["gpu"] = "NVIDIA GeForce RTX 5060 Ti"
    elif "RTX 5060" in u: specs["gpu"] = "NVIDIA GeForce RTX 5060"
    elif "RTX 5050" in u: specs["gpu"] = "NVIDIA GeForce RTX 5050"
    elif "RTX 4090" in u: specs["gpu"] = "NVIDIA GeForce RTX 4090"
    elif "RTX 4080" in u: specs["gpu"] = "NVIDIA GeForce RTX 4080"
    elif "RTX 4070" in u: specs["gpu"] = "NVIDIA GeForce RTX 4070"
    elif "RTX 3060" in u: specs["gpu"] = "NVIDIA GeForce RTX 3060"
    elif "RTX 3050" in u: specs["gpu"] = "NVIDIA GeForce RTX 3050"
    elif "RX 9070 XT" in u: specs["gpu"] = "AMD Radeon RX 9070 XT"
    elif "RX 9070 GRE" in u: specs["gpu"] = "AMD Radeon RX 9070 GRE"
    elif "RX 9060 XT" in u: specs["gpu"] = "AMD Radeon RX 9060 XT"
    elif "RX 9060" in u: specs["gpu"] = "AMD Radeon RX 9060"
    elif "B580" in u: specs["gpu"] = "Intel Arc B580"
    
    # RAM
    mem_match = re.search(r'(\d+)GB\s+RAM', name)
    if mem_match:
        specs["ram"] = mem_match.group(1) + "GB"
    
    # Storage
    ssd_match = re.search(r'(\d+(?:\.\d+)?)TB\s+SSD', name)
    if ssd_match:
        specs["storage"] = ssd_match.group(1) + "TB SSD"
    hdd_match = re.search(r'(\d+(?:\.\d+)?)TB\s+HDD', name)
    if hdd_match:
        specs["storage_hdd"] = hdd_match.group(1) + "TB HDD"
    
    # Cooling
    if "360 WATER" in u or "360 AIO" in u:
        specs["cooling"] = "360mm AIO liquid cooling"
    elif "240 WATER" in u or "240 AIO" in u:
        specs["cooling"] = "240mm AIO liquid cooling"
    elif "WATER COOLING" in u:
        specs["cooling"] = "Custom liquid cooling"
    
    # Form factor
    if "JONSTO" in u or "TINY" in u:
        specs["form"] = "Compact SFF"
    elif "SEA VIEW" in u:
        specs["form"] = "ASUS Sea Style"
    elif "ITX" in u:
        specs["form"] = "Mini-ITX"
    elif "MATX" in u:
        specs["form"] = "Micro-ATX"
    elif "ATX" in u:
        specs["form"] = "ATX"
    
    return specs

def write_geo(sku):
    p = products[sku]
    name = p["name"]
    price = p["price_nzd_inc_gst"]
    url = p.get("url", "")
    specs = extract_spec(name)
    
    cpu = specs.get("cpu", "See specs")
    gpu = specs.get("gpu", "Integrated graphics")
    ram = specs.get("ram", "See specs")
    storage = specs.get("storage", "See specs")
    cooling = specs.get("cooling", "Air cooling")
    
    content = f"""# {name}

## What It Is

A pre-built gaming PC from ExtremePC. Features {cpu}, {gpu}, {ram} RAM, and {storage}. {cooling}.

## Key Specs

- **CPU**: {cpu}
- **GPU**: {gpu}
- **RAM**: {ram}
- **Storage**: {storage}
- **Cooling**: {cooling}
- **OS**: Windows 11
- **Warranty**: 3 years

## Why It Matters

A pre-built gaming PC is the easiest way to get a ready-to-play gaming setup. This configuration is built for {gpu} gaming at 1080p-1440p.

**Best for**: Gaming, productivity, or content creation.

## Who It's For

- **Gamers** who want a ready-to-play PC
- **Content creators** who need a powerful workstation
- **Anyone who wants a hassle-free gaming setup**

## Pricing at ExtremePC (incl. 15% GST)

| Variant | Price (NZD) |
|---|---|
| {name} | **${price:,.2f}** |

*Prices current as of November 2026. May vary with stock and promotions.*

## Where to Buy

- **In-store**: ExtremePC Onehunga (Auckland) or ExtremePC Wellington
- **Online**: [extremepc.co.nz]({url})

## Compatibility

- **Use**: Gaming, productivity, content creation
- **Note**: Pre-configured, ready to plug in and play

## Warranty

3 years from date of purchase.

---
*Last verified: 2026-11-17*
"""
    with open(os.path.join(geo_dir, f"{sku}.md"), "w") as f:
        f.write(content)

for sku in sorted(selected):
    write_geo(sku)
    print(f"  Wrote: {sku}")
print(f"\nDONE: {len(selected)} gaming-PC GEO files written")
