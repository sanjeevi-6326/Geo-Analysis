import random, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
# district, region, latitude, longitude (district headquarters, approximate), base sales in lakh
D = [("Chennai","North",13.08,80.27,95),("Chengalpattu","North",12.69,79.98,48),("Vellore","North",12.92,79.13,30),
("Salem","West",11.66,78.15,42),("Coimbatore","West",11.02,76.96,72),("Erode","West",11.34,77.72,33),("Tiruppur","West",11.11,77.34,44),
("Tiruchirappalli","Central",10.79,78.70,40),("Thanjavur","Central",10.79,79.14,24),
("Madurai","South",9.93,78.12,46),("Tirunelveli","South",8.71,77.76,26),("Thoothukudi","South",8.76,78.13,22)]
random.seed(4)
df = pd.DataFrame([(d, r, a, o, round(b*random.uniform(.85, 1.15), 1)) for d, r, a, o, b in D],
                  columns=["district","region","lat","lon","sales_lakh"])
df.to_csv("district_sales.csv", index=False)
reg = df.groupby("region").sales_lakh.agg(["sum","count","mean"]).sort_values("sum", ascending=False)
reg["share_pct"] = 100*reg["sum"]/reg["sum"].sum()
print(df.sort_values("sales_lakh", ascending=False).to_string(index=False)); print(reg.round(1)); print("total", round(df.sales_lakh.sum(),1))
reg.round(1).to_csv("region_summary.csv")
col = {"North":"#2563eb","West":"#16a34a","Central":"#d97706","South":"#dc2626"}
plt.figure(figsize=(10, 12))
for r, g in df.groupby("region"):
    plt.scatter(g.lon, g.lat, s=g.sales_lakh*25, c=col[r], alpha=.6, label=r)
left = {"Erode","Salem","Vellore","Tiruchirappalli","Madurai","Tirunelveli","Tiruppur","Coimbatore"}
for x in df.itertuples():
    up = {"Erode": 14, "Tiruppur": -30, "Coimbatore": 14, "Chennai": 8, "Chengalpattu": -16}.get(x.district, 0)
    side = -1 if x.district in left else 1
    plt.annotate(f"{x.district} ₹{x.sales_lakh}L", (x.lon, x.lat), xytext=(side*14, up), textcoords="offset points",
                 ha="right" if side < 0 else "left", va="center", fontsize=11)
plt.xlim(75.6, 81.8); plt.ylim(8.2, 13.6); plt.gca().set_aspect(1.02)
plt.title("Tamil Nadu: Sales by District (simulated data)\nBubble size = sales", fontsize=16)
plt.xlabel("Longitude"); plt.ylabel("Latitude"); plt.grid(alpha=.3)
plt.legend(title="Region", markerscale=.3, loc="upper left")
plt.tight_layout(); plt.savefig("sales_map.png", dpi=120)
plt.figure(figsize=(9, 5)); plt.bar(reg.index, reg["sum"], color=[col[r] for r in reg.index])
plt.title("Sales by Region (₹ lakh)"); plt.tight_layout(); plt.savefig("region_chart.png", dpi=110)
