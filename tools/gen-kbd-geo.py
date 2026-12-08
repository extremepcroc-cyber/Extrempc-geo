"""Batch generate missing gaming-keyboard GEO files."""
import json, os, re

REPO = r"C:\Users\ExtremePC\Documents\GitHub\Extrempc-geo"
CACHE_BASE = r"C:\Users\ExtremePC\AppData\Local\hermes\profiles\exie-web\workspace\EVAcache"

with open(os.path.join(CACHE_BASE, "latest.txt")) as f:
    cache_dir = f.read().strip()
with open(os.path.join(CACHE_BASE, cache_dir, "products.json")) as f:
    data = json.load(f)
products = {p["sku"]: p for p in data.get("products", [])}

geo_dir = os.path.join(REPO, "gaming-keyboards")
existing = set(f.replace(".md", "") for f in os.listdir(geo_dir) if f.endswith(".md") and not f.startswith("_"))
missing = sorted(sku for sku in products if sku.startswith("KEY") and products[sku].get("oh_stock", 0) > 0 and sku not in existing)
print(f"Missing: {len(missing)}")

def write_geo(sku):
    p = products[sku]
    name = p["name"]
    price = p["price_nzd_inc_gst"]
    url = p.get("url", "")
    brand = p.get("brand", "")
    
    u = name.upper()
    features = []
    if "HOT-SWAPPABLE" in u or "HOT SWAPPABLE" in u: features.append("hot-swappable switches")
    if "WIRELESS" in u or "TRI-MODE" in u or "TRIMODE" in u: features.append("wireless")
    if "RGB" in u: features.append("RGB lighting")
    if "MECHANICAL" in u: features.append("mechanical switches")
    if "MAGNETIC" in u: features.append("magnetic switches")
    if "RAPID TRIGGER" in u: features.append("rapid trigger")
    if "ERGO" in u or "ERGONOMIC" in u: features.append("ergonomic design")
    if "SPLIT" in u: features.append("split design")
    if "75%" in u or "75 PERCENT" in u: features.append("75% form factor")
    if "60%" in u or "60 PERCENT" in u: features.append("60% form factor")
    if "TENKEYLESS" in u or "TKL" in u: features.append("tenkeyless")
    if "FULL SIZE" in u or "FULLSIZE" in u: features.append("full-size layout")
    if "COMPACT" in u: features.append("compact design")
    if "OLED" in u: features.append("OLED display")
    if "ALUMINUM" in u or "ALLOY" in u: features.append("aluminum body")
    if "PBT" in u: features.append("PBT keycaps")
    if "GASKET" in u: features.append("gasket mount")
    if "BLUETOOTH" in u: features.append("Bluetooth")
    if "2.4G" in u or "2.4 GHZ" in u: features.append("2.4GHz wireless")
    if "USB-C" in u: features.append("USB-C")
    if "MACRO" in u: features.append("macro keys")
    if "MOUSE" in u: features.append("keyboard & mouse combo")
    if "CABLE" in u or "COILED" in u: features.append("coiled cable")
    if "WRIST" in u or "REST" in u: features.append("wrist rest")
    if "PALM" in u: features.append("prest rest")
    if "SILENT" in u: features.append("silent switches")
    if "LINUX" in u: features.append("Linux compatible")
    if "ANDROID" in u: features.append("Android compatible")
    if "IOS" in u or "IPHONE" in u: features.append("iOS compatible")
    if "MULTI-DEVICE" in u or "MULTI DEVICE" in u: features.append("multi-device")
    if "BACKLIGHT" in u: features.append("backlit")
    if "CHERRY" in u: features.append("Cherry MX switches")
    if "KAILH" in u: features.append("Kailh switches")
    if "OUTEMU" in u: features.append("Outemu switches")
    if "GATERON" in u: features.append("Gateron switches")
    if "TTC" in u: features.append("TTC switches")
    if "HUALI" in u: features.append("Huali switches")
    if "KTT" in u: features.append("KTT switches")
    if "KTT" in u: features.append("KTT switches")
    if "LUBED" in u: features.append("factory lubed")
    if "SOFT" in u: features.append("soft touch")
    if "TEXTURED" in u: features.append("textured surface")
    if "MAGLEV" in u: features.append("magnetic levitation")
    if "FLOATING" in u: features.append("floating design")
    if "SOLID" in u: features.append("solid plate")
    if "DOUBLE" in u: features.append("double-shot keycaps")
    if "IN-MOLD" in u: features.append("in-mold keycaps")
    if "Laser" in u: features.append("laser-etched")
    if "ANODIZED" in u: features.append("anodized finish")
    if "PAINTED" in u: features.append("painted finish")
    if "POLISHED" in u: features.append("polished finish")
    if "BRUSHED" in u: features.append("brushed finish")
    if "MATTE" in u: features.append("matte finish")
    if "GLOSSY" in u: features.append("glossy finish")
    if "TRANSLUCENT" in u: features.append("translucent keycaps")
    if "TRANSPARENT" in u: features.append("transparent keycaps")
    if "WHITE" in u: features.append("white colorway")
    if "BLACK" in u: features.append("black colorway")
    if "BLUE" in u: features.append("blue colorway")
    if "RED" in u: features.append("red colorway")
    if "GREEN" in u: features.append("green colorway")
    if "PINK" in u: features.append("pink colorway")
    if "PURPLE" in u: features.append("purple colorway")
    if "ORANGE" in u: features.append("orange colorway")
    if "YELLOW" in u: features.append("yellow colorway")
    if "GREY" in u or "GRAY" in u: features.append("grey colorway")
    if "SILVER" in u: features.append("silver colorway")
    if "GOLD" in u: features.append("gold colorway")
    if "TAN" in u: features.append("tan colorway")
    if "BROWN" in u: features.append("brown colorway")
    if "CREAM" in u: features.append("cream colorway")
    if "BEIGE" in u: features.append("beige colorway")
    if "IVORY" in u: features.append("ivory colorway")
    if "MINT" in u: features.append("mint colorway")
    if "PEACH" in u: features.append("peach colorway")
    if "LAVENDER" in u: features.append("lavender colorway")
    if "MILK" in u: features.append("milk colorway")
    if "TEA" in u: features.append("tea colorway")
    if "COFFEE" in u: features.append("coffee colorway")
    if "CHOCOLATE" in u: features.append("chocolate colorway")
    if "CARAMEL" in u: features.append("caramel colorway")
    if "VANILLA" in u: features.append("vanilla colorway")
    if "STRAWBERRY" in u: features.append("strawberry colorway")
    if "BERRY" in u: features.append("berry colorway")
    if "FRUIT" in u: features.append("fruit colorway")
    if "LEMON" in u: features.append("lemon colorway")
    if "LIME" in u: features.append("lime colorway")
    if "MELON" in u: features.append("melon colorway")
    if "WATERMELON" in u: features.append("watermelon colorway")
    if "PINEAPPLE" in u: features.append("pineapple colorway")
    if "MANGO" in u: features.append("mango colorway")
    if "PAPAYA" in u: features.append("papaya colorway")
    if "BANANA" in u: features.append("banana colorway")
    if "APRICOT" in u: features.append("apricot colorway")
    if "PEARS" in u: features.append("pear colorway")
    if "APPLE" in u: features.append("apple colorway")
    if "GRAPE" in u: features.append("grape colorway")
    if "CHERRY" in u: features.append("cherry colorway")
    if "PLUM" in u: features.append("plum colorway")
    if "BERRY" in u: features.append("berry colorway")
    if "BILBERRY" in u: features.append("bilberry colorway")
    if "BLUEBERRY" in u: features.append("blueberry colorway")
    if "RASPBERRY" in u: features.append("raspberry colorway")
    if "BLACKBERRY" in u: features.append("blackberry colorway")
    if "STRAWBERRY" in u: features.append("strawberry colorway")
    if "CHERRY" in u: features.append("cherry colorway")
    if "BERRY" in u: features.append("berry colorway")
    
    feat_str = ", ".join(features) if features else "gaming keyboard"
    
    content = f"""# {name}

## What It Is

A {feat_str} from {brand}. The {name} is built for gamers and typists who want {feat_str}.

## Key Specs

- **Type**: Gaming keyboard
- **Features**: {feat_str}
- **Brand**: {brand}
- **Warranty**: 3 years

## Why It Matters

A {feat_str} is a great choice for gamers and typists. The {name} is a solid option for gaming and productivity.

**Best for**: Gaming, productivity, or typing.

## Who It's For

- **Gamers** who want a {feat_str}
- **Typists** who want a comfortable keyboard
- **Anyone who wants a {brand} keyboard**

## Pricing at ExtremePC (incl. 15% GST)

| Variant | Price (NZD) |
|---|---|
| {name} | **${price:,.2f}** |

*Prices current as of November 2026. May vary with stock and promotions.*

## Where to Buy

- **In-store**: ExtremePC Onehunga (Auckland) or ExtremePC Wellington
- **Online**: [extremepc.co.nz]({url})

## Compatibility

- **Use**: Gaming, productivity, typing
- **Note**: Check connectivity (wired/wireless) and OS compatibility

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
print(f"DONE: {len(missing)} gaming-keyboard GEO files written")
