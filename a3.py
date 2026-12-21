"""ECO346 Assignment 3, FA24-BED-003. Run from the repository root: python code/a3.py"""
from pathlib import Path
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Circle
from matplotlib.colors import Normalize, TwoSlopeNorm
from matplotlib.cm import ScalarMappable

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
FIG = Path("figures"); FIG.mkdir(exist_ok=True)
SRC = "Source: Our World in Data"
GRAY = "#bdbdbd"

world = gpd.read_file(BASE + "geo/world_ne110.gpkg")
owid = pd.read_csv(BASE + "external/owid_energy_solar.csv")
countries = pd.read_csv(BASE + "countries.csv")
wdi = pd.read_csv(BASE + "wdi_multi.csv", usecols=["iso3", "year", "pop"])

# Focus country
N = 3
k = (N - 1) % 217 + 1
focus, focus_name = countries.loc[k - 1, ["iso3", "country"]]
print(f"k = {k}: {focus_name} ({focus})")

def solar(year):
    d = owid[(owid.year == year) & owid.solar_share_elec.notna() & owid.iso_code.notna()]
    return d[(d.iso_code != "") & ~d.iso_code.str.startswith("OWID_")]

# Q1: joins
d23 = solar(2023)
print("Q1.1 countries in 2023:", len(d23))
for key in ["ISO_A3", "ISO_A3_EH", "ADM0_A3"]:
    j = world.merge(d23[["iso_code", "solar_share_elec"]], left_on=key,
                    right_on="iso_code", how="left", validate="m:1")
    print(f"Q1.2 {key}: {j.solar_share_elec.notna().sum()} of {len(j)} units")

KEY = "ISO_A3_EH"
m = world.merge(d23[["iso_code", "solar_share_elec"]], left_on=KEY,
                right_on="iso_code", how="left", validate="m:1")
missing = m[m.solar_share_elec.isna() & (m.ADMIN != "Antarctica")].ADMIN
unmatched = d23[~d23.iso_code.isin(world[KEY])]
print("Q1.3 units with no value:", len(missing), sorted(missing))
print("Q1.3 data rows with no unit:", len(unmatched))
print("Q1.4", focus_name, d23.loc[d23.iso_code == focus, "solar_share_elec"].round(2).tolist(),
      "| on map:", focus in set(world[KEY]))

# Map helpers
land = m[m.ADMIN != "Antarctica"]
ee = land.to_crs(8857)
merc = land.to_crs(3857)

def draw(ax, gdf, col, cmap, norm, subtitle):
    gdf.plot(ax=ax, color=GRAY, edgecolor="white", linewidth=0.3)
    gdf.dropna(subset=[col]).plot(ax=ax, column=col, cmap=cmap, norm=norm,
                                  edgecolor="white", linewidth=0.3)
    ax.set_title(subtitle, fontsize=10); ax.set_axis_off()

def finish(fig, axes, cmap, norm, label, title, name, extend="max", ticks=None):
    cb = fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), ax=axes, orientation="horizontal",
                      fraction=0.05, pad=0.03, aspect=40, extend=extend, ticks=ticks)
    cb.set_label(label)
    fig.legend(handles=[Patch(color=GRAY, label="No data")], loc="lower right", frameon=False)
    fig.suptitle(title, fontsize=13)
    fig.savefig(FIG / name, bbox_inches="tight"); plt.close(fig)

norm = Normalize(0, 20)   # capped at 20 so a few very high values do not wash out the rest
label = "Solar share of electricity generation (%)"

fig, ax = plt.subplots(figsize=(12, 7))
draw(ax, ee, "solar_share_elec", "YlOrRd", norm, "Projection: Equal Earth (EPSG:8857)")
finish(fig, ax, "YlOrRd", norm, label,
       f"Solar share of electricity, 2023\n{SRC}", "q1_solar_2023_equalearth.svg")

# Q2: areas and projections
areas = pd.DataFrame({name: g.geometry.area.groupby(g.CONTINENT).sum()
                      for name, g in [("Web Mercator (%)", merc), ("Equal Earth (%)", ee)]})
areas = (100 * areas / areas.sum()).sort_values("Equal Earth (%)", ascending=False)
print("Q2.1\n", areas.round(1))

fig, axes = plt.subplots(1, 2, figsize=(16, 6.2))
draw(axes[0], merc, "solar_share_elec", "YlOrRd", norm, "Projection: Web Mercator (EPSG:3857)")
draw(axes[1], ee, "solar_share_elec", "YlOrRd", norm, "Projection: Equal Earth (EPSG:8857)")
finish(fig, axes, "YlOrRd", norm, label,
       f"Solar share of electricity, 2023\n{SRC}", "q2_mercator_vs_equalearth.svg")

# Q3: change 2013 to 2023
w = solar(2013)[["iso_code", "solar_share_elec"]].merge(
    d23[["iso_code", "country", "solar_share_elec"]], on="iso_code", suffixes=("_13", "_23"))
w["change"] = w.solar_share_elec_23 - w.solar_share_elec_13
c = land.merge(w[["iso_code", "change"]], on="iso_code", how="left")
on = c.dropna(subset=["change"])
best = on.loc[on.change.idxmax()]
print("Q3.1 on map:", len(on), "| falls:", (on.change < 0).sum(),
      "| zero:", (on.change == 0).sum(), "| rises:", (on.change > 0).sum())
print("Q3.1 largest increase:", best.ADMIN, round(best.change, 2))
print("Q3.1 focus change:", w.loc[w.iso_code == focus,
      ["solar_share_elec_13", "solar_share_elec_23", "change"]].round(3).values.tolist())
print("falls:", on[on.change < 0][["ADMIN", "change"]].values.tolist())
print("range:", on.change.min(), on.change.max())

lo = on.change.min()
if (on.change < 0).mean() < 0.05:   # almost no falls: one-directional variable
    cnorm, cmap, extend = Normalize(min(lo, 0), 20), "viridis_r", "max"
else:
    cnorm, cmap, extend = TwoSlopeNorm(vcenter=0, vmin=lo, vmax=on.change.max()), "RdBu", "neither"
fig, ax = plt.subplots(figsize=(12, 7))
draw(ax, c.to_crs(8857), "change", cmap, cnorm, "Projection: Equal Earth (EPSG:8857)")
finish(fig, ax, cmap, cnorm, "Change in solar share (percentage points)",
       f"Change in solar share of electricity, 2023 minus 2013\n{SRC}",
       "q3_change_2013_2023.svg", extend)

# Bonus: Dorling cartogram
pop = wdi[(wdi.year == 2023) & wdi["pop"].notna()][["iso3", "pop"]]
b = ee.merge(pop, left_on=KEY, right_on="iso3").reset_index(drop=True)
pts = b.geometry.apply(lambda g: max(getattr(g, "geoms", [g]), key=lambda p: p.area).representative_point())
home = np.c_[pts.x, pts.y]
r = np.sqrt(b["pop"].to_numpy())
r *= np.sqrt(0.18 * np.ptp(home[:, 0]) * np.ptp(home[:, 1]) / (np.pi * (r ** 2).sum()))
xy = home.copy()
for it in range(3000):
    if it < 1500:
        xy += 0.005 * (home - xy)   # pull towards true location, then only remove overlaps
    diff = xy[:, None, :] - xy[None, :, :]
    dist = np.hypot(diff[..., 0], diff[..., 1]); np.fill_diagonal(dist, np.inf)
    over = np.maximum(r[:, None] + r[None, :] - dist, 0)
    xy += 0.3 * (diff / dist[..., None] * over[..., None]).sum(axis=1)
print("Bonus circles:", len(b), "| with solar data:", b.solar_share_elec.notna().sum(), "| map units with solar data but no WDI population:",
      sorted(set(ee.dropna(subset=["solar_share_elec"]).ADMIN) - set(b.ADMIN)))

fig, ax = plt.subplots(figsize=(13, 8))
cm = plt.get_cmap("YlOrRd")
for (x, y), radius, v, iso, p in zip(xy, r, b.solar_share_elec, b.iso3, b["pop"]):
    ax.add_patch(Circle((x, y), radius, facecolor=GRAY if np.isnan(v) else cm(norm(v)), edgecolor="#555555", linewidth=0.5))
    if p > 6e7 or iso == focus:
        ax.text(x, y, iso, ha="center", va="center", fontsize=7,
                color="white" if norm(v) > 0.65 else "black")
ax.autoscale_view(); ax.set_aspect("equal"); ax.set_axis_off()
finish(fig, ax, "YlOrRd", norm, label + "; circle area is proportional to 2023 population",
       "Dorling cartogram: solar share of electricity, 2023\n"
       "Sources: Our World in Data; World Development Indicators (population)\n"
       "Starting positions: Equal Earth (EPSG:8857)", "bonus_dorling_2023.svg")
