import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from matplotlib.gridspec import GridSpec

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("books.csv")
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df.dropna(subset=["price", "rating"], inplace=True)

PALETTE   = ["#1a1a2e", "#16213e", "#0f3460", "#e94560",
             "#f5a623", "#2ecc71", "#9b59b6"]
BG        = "#f8f9fb"
DARK      = "#1a1a2e"
ACCENT    = "#e94560"
FONT_MAIN = "DejaVu Sans"

sns.set_theme(style="whitegrid", font=FONT_MAIN)
plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor":   BG,
    "axes.edgecolor":   "#d0d4dd",
    "axes.labelcolor":  DARK,
    "text.color":       DARK,
    "xtick.color":      DARK,
    "ytick.color":      DARK,
    "grid.color":       "#e2e5ee",
    "grid.linestyle":   "--",
    "grid.alpha":       0.7,
    "font.family":      FONT_MAIN,
})

def save(fig, name):
    path = f"charts/{name}.png"
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    print(f"  ✔  Saved → {path}")
fig, ax = plt.subplots(figsize=(10, 5))

sns.histplot(df["price"], bins=25, kde=True, ax=ax,
             color=PALETTE[2], edgecolor="white", linewidth=0.6,
             line_kws={"color": ACCENT, "linewidth": 2.5})

ax.axvline(df["price"].mean(),   color=ACCENT,     linestyle="--", linewidth=1.8,
           label=f"Mean  £{df['price'].mean():.2f}")
ax.axvline(df["price"].median(), color=PALETTE[4], linestyle=":",  linewidth=1.8,
           label=f"Median £{df['price'].median():.2f}")

ax.set_title("Price Distribution of Books", fontsize=16, fontweight="bold",
             pad=16, color=DARK)
ax.set_xlabel("Price (£)", fontsize=12)
ax.set_ylabel("Number of Books", fontsize=12)
ax.legend(fontsize=11)
fig.tight_layout()
save(fig, "01_price_distribution")


rating_counts = df["rating"].value_counts().sort_index()
stars = ["★" * int(r) for r in rating_counts.index]
colors = ["#e74c3c","#e67e22","#f1c40f","#2ecc71","#1abc9c"]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(stars, rating_counts.values, color=colors,
              edgecolor="white", linewidth=1.2, width=0.55)

for bar, val in zip(bars, rating_counts.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
            str(val), ha="center", va="bottom", fontsize=12, fontweight="bold",
            color=DARK)

ax.set_title("Star Rating Distribution", fontsize=16, fontweight="bold",
             pad=16, color=DARK)
ax.set_xlabel("Star Rating", fontsize=12)
ax.set_ylabel("Number of Books", fontsize=12)
ax.set_ylim(0, rating_counts.max() * 1.15)
fig.tight_layout()
save(fig, "02_rating_distribution")


top_cats = df["category"].value_counts().head(10).sort_values()

fig, ax = plt.subplots(figsize=(10, 6))
bar_colors = sns.color_palette("Blues_r", len(top_cats))
bars = ax.barh(top_cats.index, top_cats.values,
               color=bar_colors, edgecolor="white", height=0.65)

for bar, val in zip(bars, top_cats.values):
    ax.text(val + 0.3, bar.get_y() + bar.get_height() / 2,
            str(val), va="center", fontsize=11, fontweight="bold", color=DARK)

ax.set_title("Top 10 Categories by Number of Books", fontsize=16,
             fontweight="bold", pad=16, color=DARK)
ax.set_xlabel("Number of Books", fontsize=12)
ax.set_xlim(0, top_cats.max() * 1.15)
ax.tick_params(axis="y", labelsize=11)
fig.tight_layout()
save(fig, "03_top_categories")


avg_price = (df.groupby("category")["price"]
               .mean()
               .sort_values(ascending=False)
               .head(10)
               .sort_values())

fig, ax = plt.subplots(figsize=(10, 6))
bar_colors = sns.color_palette("Oranges", len(avg_price))
bars = ax.barh(avg_price.index, avg_price.values,
               color=bar_colors, edgecolor="white", height=0.65)

for bar, val in zip(bars, avg_price.values):
    ax.text(val + 0.3, bar.get_y() + bar.get_height() / 2,
            f"£{val:.2f}", va="center", fontsize=11,
            fontweight="bold", color=DARK)

ax.set_title("Average Book Price by Category (Top 10)", fontsize=16,
             fontweight="bold", pad=16, color=DARK)
ax.set_xlabel("Average Price (£)", fontsize=12)
ax.set_xlim(0, avg_price.max() * 1.2)
ax.tick_params(axis="y", labelsize=11)
fig.tight_layout()
save(fig, "04_avg_price_by_category")


df["stars"] = df["rating"].apply(lambda r: "★" * int(r))
order = ["★","★★","★★★","★★★★","★★★★★"]
palette = {"★":"#e74c3c","★★":"#e67e22","★★★":"#f1c40f",
           "★★★★":"#2ecc71","★★★★★":"#1abc9c"}

fig, ax = plt.subplots(figsize=(10, 5))
sns.boxplot(data=df, x="stars", y="price", order=order,
            palette=palette, width=0.5, linewidth=1.4,
            flierprops={"marker":"o","markersize":4,
                        "markerfacecolor":ACCENT,"alpha":0.6},
            ax=ax)

ax.set_title("Price Distribution by Star Rating", fontsize=16,
             fontweight="bold", pad=16, color=DARK)
ax.set_xlabel("Star Rating", fontsize=12)
ax.set_ylabel("Price (£)", fontsize=12)
fig.tight_layout()
save(fig, "05_price_vs_rating_boxplot")

top_books = df.nlargest(10, "price")[["title","price","rating"]].reset_index(drop=True)
top_books["short_title"] = top_books["title"].apply(
    lambda t: t if len(t) <= 30 else t[:28] + "…"
)
top_books = top_books.sort_values("price")

fig, ax = plt.subplots(figsize=(11, 6))
bar_colors = sns.color_palette("RdPu", len(top_books))
bars = ax.barh(top_books["short_title"], top_books["price"],
               color=bar_colors, edgecolor="white", height=0.65)

for bar, (_, row) in zip(bars, top_books.iterrows()):
    stars = "★" * int(row["rating"])
    ax.text(bar.get_width() + 0.3,
            bar.get_y() + bar.get_height() / 2,
            f"£{row['price']:.2f}  {stars}",
            va="center", fontsize=10, fontweight="bold", color=DARK)

ax.set_title("Top 10 Most Expensive Books", fontsize=16,
             fontweight="bold", pad=16, color=DARK)
ax.set_xlabel("Price (£)", fontsize=12)
ax.set_xlim(0, top_books["price"].max() * 1.28)
ax.tick_params(axis="y", labelsize=10)
fig.tight_layout()
save(fig, "06_top10_expensive_books")

fig = plt.figure(figsize=(16, 10), facecolor=BG)
fig.suptitle("Books.toscrape.com — Data Analytics Dashboard",
             fontsize=20, fontweight="bold", color=DARK, y=0.98)

gs = GridSpec(2, 2, figure=fig, hspace=0.38, wspace=0.32)

# — Top-left: Price histogram
ax1 = fig.add_subplot(gs[0, 0])
sns.histplot(df["price"], bins=20, kde=True, ax=ax1,
             color=PALETTE[2], edgecolor="white",
             line_kws={"color": ACCENT, "linewidth": 2})
ax1.axvline(df["price"].mean(), color=ACCENT, linestyle="--", linewidth=1.5,
            label=f"Mean £{df['price'].mean():.2f}")
ax1.set_title("Price Distribution", fontweight="bold")
ax1.set_xlabel("Price (£)"); ax1.set_ylabel("Count")
ax1.legend(fontsize=9)

# — Top-right: Rating bar
ax2 = fig.add_subplot(gs[0, 1])
rc = df["rating"].value_counts().sort_index()
ax2.bar(["★"*int(r) for r in rc.index], rc.values,
        color=["#e74c3c","#e67e22","#f1c40f","#2ecc71","#1abc9c"],
        edgecolor="white", width=0.55)
ax2.set_title("Rating Distribution", fontweight="bold")
ax2.set_xlabel("Stars"); ax2.set_ylabel("Count")

# — Bottom-left: Top categories
ax3 = fig.add_subplot(gs[1, 0])
tc = df["category"].value_counts().head(8).sort_values()
ax3.barh(tc.index, tc.values,
         color=sns.color_palette("Blues_r", len(tc)), edgecolor="white", height=0.6)
ax3.set_title("Top 8 Categories", fontweight="bold")
ax3.set_xlabel("Books")

# — Bottom-right: Price by rating boxplot
ax4 = fig.add_subplot(gs[1, 1])
sns.boxplot(data=df, x="stars", y="price", hue="stars",
            order=order, palette=palette, legend=False,
            width=0.5, linewidth=1.2, ax=ax4,
            flierprops={"marker":"o","markersize":3,
                        "markerfacecolor":ACCENT,"alpha":0.5})
ax4.set_title("Price by Star Rating", fontweight="bold")
ax4.set_xlabel("Rating"); ax4.set_ylabel("Price (£)")

save(fig, "00_dashboard")

print("\n✅  All 7 charts saved to the charts/ folder.")
print("    Share the dashboard (00_dashboard.png) on LinkedIn for maximum impact!")
