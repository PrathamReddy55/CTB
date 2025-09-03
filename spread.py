import yfinance as yf
import matplotlib.pyplot as plt

# tickers
tickers = ["AAPL", "^GSPC", "META"]
data = yf.download(tickers, start="2020-03-16", end="2025-09-02")["Close"]

# normalize
normalized = data / data.iloc[0] * 100

# calculate spread
spread_high = normalized.max(axis=1)
spread_low = normalized.min(axis=1)
spread_width = spread_high - spread_low

# stats for spread
median_spread = spread_width.median()
variance_spread = spread_width.var()

# color-blind friendly palette (greens + dark tones)
colors = {
    "AAPL": "#1b7837",   # dark green
    "META": "#a6dba0",   # light green
    "^GSPC": "#000000"   # very dark green / almost black
}

# plot all stocks
plt.figure(figsize=(12,6))
for col in normalized.columns:
    plt.plot(normalized.index, normalized[col], label=col, color=colors[col], linewidth=2)

# add shaded spread area (neutral gray for clarity)
plt.fill_between(normalized.index, spread_low, spread_high, color="gray", alpha=0.2, label="Spread")

# labels, legend, grid
plt.title("Apple and Meta vs. GSPC (S&P 500) - Normalized Stock Performance & Spread", fontsize=14)
plt.xlabel("Year")
plt.ylabel("Normalized Price (Base = 100)")
plt.legend()
plt.grid(True, linestyle=":", alpha=0.6)

# source
plt.figtext(0.9, 0.01, "Source: Yahoo Finance", ha="right", fontsize=8)

# add annotation box with stats
textstr = f"Spread Median: {median_spread:.2f}\nSpread Variance: {variance_spread:.2f}"
plt.gca().text(
    0.02, 0.95, textstr, transform=plt.gca().transAxes,
    fontsize=10, verticalalignment="top",
    bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.7)
)

# save and show
plt.savefig("chart_with_spread_colorblind.png", dpi=300, bbox_inches="tight")
plt.show()
