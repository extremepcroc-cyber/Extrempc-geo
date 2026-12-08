import json, os
base = os.path.expanduser("~/AppData/Local/hermes/profiles/exie-web/workspace/EVAcache")
OLD, NEW = "2026-11-14", "2026-11-15"
def load(d):
    with open(os.path.join(base, d, "products.json"), encoding="utf-8") as f:
        data = json.load(f)
    return {it["sku"]: it for it in data.get("products", [])}

old = load(OLD); new = load(NEW)
print("old:", len(old), "new:", len(new))
gone = set(old) - set(new); added = set(new) - set(old); common = set(old) & set(new)
price_chg = [s for s in common if old[s].get("calculated_price") != new[s].get("calculated_price") or old[s].get("price") != new[s].get("price")]
stock_chg = [s for s in common if old[s].get("oh_stock") != new[s].get("oh_stock")]

print(f"\nGONE ({len(gone)}):")
for s in sorted(gone):
    p = old[s]; print(f"  {s} | {p.get('name','')[:75]} | calc ${p.get('calculated_price')} list ${p.get('price')} | OH={p.get('oh_stock')}")

print(f"\nADDED ({len(added)}):")
for s in sorted(added):
    p = new[s]; print(f"  {s} | {p.get('name','')[:75]} | calc ${p.get('calculated_price')} list ${p.get('price')} | OH={p.get('oh_stock')}")

print(f"\nPRICE CHG ({len(price_chg)}):")
for s in sorted(price_chg):
    o,n = old[s],new[s]
    print(f"  {s} | {n.get('name','')[:60]} | calc {o.get('calculated_price')}->{n.get('calculated_price')} | list {o.get('price')}->{n.get('price')} | OH {o.get('oh_stock')}->{n.get('oh_stock')}")

def tier(v):
    if v is None: return "?"
    return "plenty" if v > 5 else ("few" if v >= 1 else "OOS")
print(f"\nSTOCK TIER CHANGES (of {len(stock_chg)} total moves):")
for s in sorted(stock_chg):
    o,n = old[s],new[s]
    if tier(o.get("oh_stock")) != tier(n.get("oh_stock")):
        print(f"  {s} | {new[s].get('name','')[:60]} | OH {o.get('oh_stock')}->{n.get('oh_stock')}")
