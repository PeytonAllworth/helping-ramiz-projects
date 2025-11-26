# Quick Chart Reference Guide

This guide explains what each chart shows and when to use it.

## 🎯 Start Here: Most Important Charts

### 1. Correlation Heatmap
**Files**: `correlation_heatmap_2024_present.png`

**What it shows**: Color-coded matrix of all correlations at a glance.

**Why it matters**: Easiest way to see which assets move together. Red = strong positive correlation.

**Ask ChatGPT**: "What does this correlation heatmap tell me about Bitcoin and these stocks?"

---

### 2. Beta to Bitcoin
**Files**: `beta_to_bitcoin_2024_present.png`

**What it shows**: How much each stock amplifies Bitcoin's moves.

**Why it matters**: 
- Beta 1.5 = If Bitcoin moves 10%, this stock moves 15% (1.5x leverage)
- Beta 0.5 = If Bitcoin moves 10%, this stock moves 5% (0.5x leverage)
- Critical for understanding your actual exposure to Bitcoin price

**Ask ChatGPT**: "Explain what beta means and how I can use this information for trading."

---

### 3. Volatility Comparison
**Files**: `volatility_comparison_2024_present.png`

**What it shows**: Which assets have the biggest price swings (risk measure).

**Why it matters**: 
- Options prices are based on volatility
- Higher volatility = more expensive options but bigger potential payoffs
- Shows which assets are "wild" vs "stable"

**Ask ChatGPT**: "How does volatility affect options pricing? Which asset has the highest risk?"

---

### 4. Risk vs Return Scatter
**Files**: `risk_return_scatter_2024_present.png`

**What it shows**: Trade-off between risk (volatility) and reward (returns).

**Why it matters**: 
- Upper-left = Best (high return, low risk)
- Lower-right = Worst (low return, high risk)
- Shows if the risk is worth the potential reward

**Ask ChatGPT**: "Which asset has the best risk-adjusted returns in this chart?"

---

## 📊 Additional Analysis Charts

### 5. Return Distribution Histograms
**Files**: `return_distributions_2024_present.png`

**What it shows**: How often each asset has good days vs bad days, and frequency of extreme moves.

**Why it matters**: 
- Shows if returns are predictable (bell curve) or have lots of surprises (fat tails)
- Fat tails = higher risk but also bigger opportunities for options traders

**Ask ChatGPT**: "What do these histograms tell me about risk and extreme price moves?"

---

### 6. Normalized Price Charts (Log Scale)
**Files**: `normalized_prices_log_2024_present.png`

**What it shows**: How much you would have made if you invested $1 at the start.

**Why it matters**: 
- Easy visual comparison of performance
- Log scale makes percentage changes easier to compare

**Ask ChatGPT**: "Which asset performed best and by how much?"

---

### 7. Scatter Plots (Individual Pairs)
**Files**: `scatter_BTC_USD_vs_MSTR_2024_present.png`, etc.

**What it shows**: Each dot is one trading day. Pattern shows relationship strength.

**Why it matters**: 
- Tight diagonal line = strong correlation
- Random scatter = weak correlation
- Shows if the relationship is consistent or noisy

**Ask ChatGPT**: "What does this scatter plot tell me about how these two assets move together?"

---

## 📁 CSV Data Files

### Pairwise Correlations
**Files**: `pairwise_correlations_2024_present.csv`

**What it contains**: Correlation values for specific pairs (MSTR-BTC, MARA-BTC, etc.)

**Use for**: Exact numbers for analysis, copying into your own spreadsheets

---

### Correlation Matrix
**Files**: `matrix_correlations_2024_present.csv`

**What it contains**: Full correlation matrix for all four assets

**Use for**: Complete view of all relationships, importing into financial software

---

## 🕐 Comparing Time Periods

Every chart exists for two time periods:

- **`2020_2025`**: Full 5-year view (longer history, more data)
- **`2024_present`**: Recent 2-year view (more relevant for current trends)

**Key insight**: Compare both periods! If correlations are INCREASING over time, it means the relationships are getting stronger (stocks becoming more tied to Bitcoin).

---

## 💬 How to Learn More

For ANY chart:
1. Open the image
2. Take a screenshot or describe what you see
3. Ask ChatGPT: "I'm looking at [chart name]. Can you explain what this means and what insights I should take away?"

All charts have descriptive titles and labels designed to be self-explanatory!

---

## 🎓 Key Takeaways from Current Data

**Based on 2024-Present analysis:**

1. **MSTR (MicroStrategy)** has the STRONGEST correlation to Bitcoin (0.71) and likely the highest beta
2. **MARA (Marathon Digital)** also strongly correlated (0.62)
3. **SMLR (Semler Scientific)** has weaker but GROWING correlation (0.40, up from 0.22)
4. ALL correlations are INCREASING in recent period = stocks becoming more tied to Bitcoin

**What this means:**
- These stocks are increasingly acting as "levered Bitcoin plays"
- If you believe in Bitcoin, these stocks may offer leveraged exposure
- Options on these stocks are essentially bets on Bitcoin volatility
- Diversification benefit between these stocks is LIMITED (they all move with BTC)

---

**Questions? Copy any chart title and ask ChatGPT to explain it!**

