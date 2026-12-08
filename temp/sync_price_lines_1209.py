import os, json

BASE = "C:/Users/ExtremePC/Documents/GitHub/Extrempc-geo"
J = lambda *a: "/".join(a)

CHANGED = {
 "COOTHEAE240WV3":(92.0,99.0,True),"COOTMRAS120ED":(63.25,79.0,True),
 "COOTMRAS120V2P":(51.75,58.99,True),"COOTMRAS120VB":(69.0,89.0,True),
 "COOTMRAS120VW":(86.25,99.0,True),"COOTMRAX120RDB":(63.25,69.0,True),
 "COOTMRAX120RSEA":(46.0,58.99,True),"COOTMRBA12ED":(74.75,89.0,True),
 "COOTMRFWP360B":(207.0,218.99,True),"COOTMRFWP360W":(224.25,249.0,True),
 "COOTMRLV36UW":(362.25,379.01,True),"COOTMRPA120DAB":(126.5,159.0,True),
 "COOTMRPA14DW":(97.75,138.99,True),"COOTMRPS120SEB":(109.25,129.0,True),
 "COOTMRPS12DW":(115.0,149.01,True),"COOTMRPV36AB":(201.25,218.99,True),
 "COOTMRRK12DB":(74.75,118.99,True),"COOTMRRK12DW":(97.75,129.0,True),
 "COOTMRRV36TB":(414.0,429.0,True),"COOTMRSV360B":(281.75,299.0,True),
 "COOTMRSV360W":(281.75,299.0,True),"COOTMRTF44G":(8.05,9.0,True),
 "COOTMRTF82G":(12.65,15.0,True),"COOTMRTFX2G":(20.7,25.0,True),
 "COOTMRTLM12RWS":(17.25,19.0,True),"COOTMRTV36AB":(304.75,329.0,True),
 "COOTMRTV36AW":(304.75,329.0,True),"COOTMRWV36TB":(379.5,409.01,True),
 "COOTMRWV36TW":(442.75,459.0,True),
 "GPUASR9060XTSL16":(1115.5,1149.0,True),"GPUASR9070XTC16G":(1897.5,1949.0,True),
 "GPUPAL56TD8":(1012.0,1039.0,True),"GPUPALI356T":(1707.75,1789.0,True),
 "PSUGIG650SSI":(109.0,109.0,False),"PSUGIGP650SS":(109.0,109.0,False),
 "PSUSEGGM650WW":(109.25,148.99,True),"PSUSEGGM850W1B":(143.75,169.0,True),
 "PSUSILTR1000":(212.75,218.99,True),"PSUTMRKG650":(115.0,138.99,True),
 "PSUTMRKG750":(132.25,149.01,True),"PSUTMRKG850":(161.0,188.99,True),
 "PSUTMRKG850W":(179.0,179.0,False),
 "MOSLAMAMSS":(58.99,58.99,False),"MOSLAMAOGV2SS":(58.99,58.99,False),
}

def fmt(v): return f"{v:,.2f}"

def pk_line(sku):
    calc, lst, sale = CHANGED[sku]
    if sale:
        return f"**Price:** NZD ${fmt(calc)} (incl. GST, on sale 2026-12-09 from ${fmt(lst)} — Christmas Sale, BC API verified)"
    return f"**Price:** NZD ${fmt(calc)} (incl. GST, BC API verified 2026-12-09)"

def root_line(sku):
    calc, lst, sale = CHANGED[sku]
    if sale:
        return f"**Price:** ${fmt(calc)} inc GST (on sale 2026-12-09, Christmas Sale, from ${fmt(lst)} — BC API verified)"
    return f"**Price:** ${fmt(calc)} inc GST (BC API verified 2026-12-09)"

def process(path):
    if not os.path.exists(path): return None
    sku = os.path.basename(path)[:-3]
    if sku not in CHANGED: return None
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    for i,ln in enumerate(lines):
        if ln.strip().startswith("**Price:**"):
            use_root = ("NZD" not in ln)
            lines[i] = (root_line(sku) if use_root else pk_line(sku)) + "\n"
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(lines)
            return "updated"
    return "no-price-line"

updated, noprice = [], []
for sku in CHANGED:
    for sub in ["cooling","video-cards","gpus","power-supplies","gaming-mice","mice","keyboards","computer-cases","motherboards"]:
        for tree in [BASE, J(BASE,"product-knowledge")]:
            p = J(tree, sub, sku+".md")
            r = process(p)
            if r=="updated": updated.append(p.replace(BASE,"."))
            elif r=="no-price-line": noprice.append(p.replace(BASE,"."))
print("UPDATED:",len(updated))
for u in updated: print("  ",u)
print("NO PRICE LINE:",len(noprice))
for n in noprice: print("  ",n)
