# Helping Ramiz Projects

Mini code projects to help my friend Ramiz explore Bitcoin and related stocks.

💡 **NEW TO OPTIONS?** Start here: [`OPTIONS_GUIDE.md`](OPTIONS_GUIDE.md) - Complete beginner's guide to options trading with chart explanations!

📊 **Want chart details?** Check out: [`CHART_GUIDE.md`](CHART_GUIDE.md) - Quick reference for every chart type.

---

## Bitcoin & Stock Correlation Analysis

This project analyzes the correlation between Bitcoin (BTC-USD) and several stocks with Bitcoin exposure:
- **MSTR** (MicroStrategy)
- **MARA** (Marathon Digital)
- **SMLR** (Semler Scientific)

The analysis compares two time periods:
1. **2020-2025**: Full 5-year view
2. **2024-Present**: Recent 2-year view

### 📊 Charts and Data Already Generated!

**All the correlation charts and data files are ready to view** — no need to run anything! Just open:

- **`charts/` folder** - Contains 38 PNG images with comprehensive visualizations:
  
  **Correlation Analysis:**
  - **Scatter Plots**: Daily return correlations with correlation coefficients in titles
  - **Correlation Heatmaps**: Color-coded matrix showing all relationships at a glance
  
  **Price Performance:**
  - **Normalized Price Charts**: Linear and log scale showing how each asset performed
  
  **Risk Analysis:**
  - **Volatility Comparison**: Bar chart showing risk levels (critical for options pricing!)
  - **Return Distributions**: Histograms showing frequency of gains/losses and extreme moves
  - **Beta to Bitcoin**: Shows how much each stock amplifies or dampens Bitcoin's moves
  - **Risk vs Return**: Scatter plot showing the trade-off between risk and reward
  - **Maximum Drawdown**: Shows worst peak-to-trough losses
  
  **Options-Focused Charts (NEW!):**
  - **Rolling Volatility**: Shows when options were cheap vs expensive over time
  - **Volatility Percentile**: Shows if current volatility is high or low historically
  - **Bitcoin Move Comparison**: How much stocks move when Bitcoin moves (leverage effect)
  - **Win Rate Analysis**: Percentage of profitable days and average win/loss
  - **Volatility Term Structure**: Compares 30, 60, 90-day volatility
  - **Options Strategy Backtests**: Shows actual results of covered calls and protective puts vs buy & hold
  
- **`output/` folder** - Contains 4 CSV files with correlation data:
  - Pairwise correlations between specific assets
  - Full correlation matrices for all four assets

### 📈 Key Findings (Already Computed)

**2020-2025 Period:**
- MSTR vs BTC-USD: **0.65 correlation** (strong positive)
- MARA vs BTC-USD: **0.57 correlation** (moderate-strong positive)
- SMLR vs BTC-USD: **0.22 correlation** (weak positive)

**2024-Present Period:**
- MSTR vs BTC-USD: **0.71 correlation** (strong positive, increasing!)
- MARA vs BTC-USD: **0.62 correlation** (moderate-strong positive)
- SMLR vs BTC-USD: **0.40 correlation** (moderate positive, increasing!)

Higher correlations in recent periods suggest these stocks are becoming more closely tied to Bitcoin's price movements!

---

### 📚 Understanding the Charts

Each chart type tells you something different. All charts have descriptive titles and labels. If you want to understand a chart better, just take a screenshot and ask ChatGPT: "What does this chart tell me?"

#### 1. **Volatility Comparison** 
Shows how "wild" or "stable" each asset is. Higher volatility = more price swings = higher risk (but also potential for bigger gains). This is the foundation of options pricing—more volatile assets have more expensive options.

#### 2. **Return Distribution Histograms**
Shows how often each asset has good days vs bad days, and how extreme the moves can be. "Fat tails" (lots of extreme moves) mean higher risk of surprises. Normal bell curves mean more predictable behavior.

#### 3. **Correlation Heatmap**
A color-coded table showing all relationships at once. Red = assets move together, Blue = assets move opposite, White = no relationship. Easy way to see everything at a glance!

#### 4. **Beta to Bitcoin**
The most important chart for traders! Beta tells you:
- **Beta = 1.0**: Moves exactly with Bitcoin (if BTC goes up 10%, this goes up 10%)
- **Beta > 1.0**: Amplifies Bitcoin's moves (if BTC goes up 10%, this goes up 15%)
- **Beta < 1.0**: Dampens Bitcoin's moves (if BTC goes up 10%, this goes up 5%)

Higher beta = more leverage to Bitcoin's price action.

#### 5. **Risk vs Return Scatter**
Shows which assets give you the best "bang for your buck." Upper-left is ideal (high returns, low risk). Lower-right is bad (low returns, high risk). Helps you compare if the risk is worth the potential reward.

#### 6. **Scatter Plots**
Each dot is one day. Shows if two assets move together (diagonal line) or independently (scattered randomly). The correlation number in the title quantifies the relationship.

#### 7. **Price Performance Charts**
Shows how much you would have made (or lost) if you invested $1 in each asset at the start. Log scale makes it easier to compare percentage changes when prices are very different.

---

### 💡 Understanding Key Terms

**Correlation**: How closely two assets move together (-1 to +1)
- **+1**: Perfect positive correlation (move together)
- **0**: No correlation (move independently)
- **-1**: Perfect negative correlation (move opposite)

**Volatility**: How much prices swing up and down (risk measure). Annualized percentage.

**Beta**: How much an asset moves relative to Bitcoin. Critical for leverage and hedging.

**Sharpe Ratio**: Return per unit of risk (shown in risk-return chart). Higher = better.

**Skewness**: Whether returns are symmetric or have a "tail" to one side (shown in distributions).

---

### 🎯 Most Important Charts for Options Trading

If you're new to options, start with these charts in this order:

**ESSENTIAL (Start Here):**
1. **Options Strategy Backtests** - See actual results of covered calls & protective puts vs buy & hold. Makes options CONCRETE!
2. **Rolling Volatility** - Shows when options were cheap vs expensive. Teaches you WHEN to trade.
3. **Volatility Percentile** - Is volatility high or low right now? Should you buy or sell options?
4. **Win Rate Analysis** - Shows odds of success for directional bets (calls/puts)

**IMPORTANT (Read Next):**
5. **Volatility Comparison** - Options prices are based on volatility. Higher vol = higher premiums.
6. **Beta to Bitcoin** - Shows leverage effect. MSTR with Beta 1.5 = 1.5x leveraged BTC play.
7. **Maximum Drawdown** - Shows worst losses. Helps determine if protective puts are worth it.
8. **Bitcoin Move Comparison** - Makes the leverage effect intuitive and visual.

**ADVANCED (For Deeper Understanding):**
9. **Volatility Term Structure** - Helps choose expiration dates for options.
10. **Return Distributions** - Shows frequency of extreme moves (options opportunities).
11. **Risk vs Return** - Shows if the risk is worth the potential reward.

These charts provide a complete options education from beginner to advanced!

### How to View the Charts

Simply open the folders in Finder:
1. **`charts/`** - Double-click any PNG file to view the visualizations
2. **`output/`** - Double-click any CSV file to open in Excel, Numbers, or any spreadsheet app

That's it! Everything is ready to explore.

#### 📋 Chart Index (What to Look At)

**For beginners to options (START HERE):**
- `options_strategy_backtest_2024_present.png` - ⭐ BEST STARTING POINT: See covered calls & protective puts in action
- `rolling_volatility_2024_present.png` - When were options cheap vs expensive?
- `volatility_percentile_2024_present.png` - Is NOW a good time to buy/sell options?
- `win_rate_analysis_2024_present.png` - Odds of success for calls/puts

**For options pricing & timing:**
- `volatility_comparison_2024_present.png` - Which assets have expensive vs cheap options
- `maximum_drawdown_2024_present.png` - Worst losses (shows value of protective puts)
- `volatility_term_structure_2024_present.png` - Which expiration dates to choose
- `bitcoin_move_comparison_2024_present.png` - Visual leverage effect

**For correlation analysis:**
- `correlation_heatmap_2024_present.png` - Best single chart to see all relationships
- `beta_to_bitcoin_2024_present.png` - ⭐ CRITICAL: Shows leverage to Bitcoin (2x, 1.5x, etc.)
- `scatter_BTC_USD_vs_MSTR_2024_present.png` - MSTR's relationship to Bitcoin
- `scatter_BTC_USD_vs_MARA_2024_present.png` - MARA's relationship to Bitcoin

**For investment decisions:**
- `risk_return_scatter_2024_present.png` - Best risk-adjusted returns
- `return_distributions_2024_present.png` - Frequency of wins/losses
- `normalized_prices_log_2024_present.png` - Price performance comparison
- All CSV files in `output/` folder - Raw correlation data for spreadsheet analysis

💡 **Tip**: Start with the 2024_present charts (most recent data), then compare to 2020_2025 charts to see how relationships have changed over time!

---

### (Optional) How to Regenerate with Fresh Data

If you want to update the analysis with the latest market data in the future:

#### Step 1: Open Terminal
1. Open the Terminal app (you can find it in Applications → Utilities)
2. Navigate to this project folder:
   ```bash
   cd /Users/peytonallworth/helping-ramiz-projects
   ```

#### Step 2: Set Up a Virtual Environment (First Time Only)
This keeps the project dependencies isolated from your system Python:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Step 3: Install Dependencies (First Time Only)
Install all the required Python packages:
```bash
pip install -r requirements.txt
```

#### Step 4: Run the Analysis
Simply run:
```bash
python correlations.py
```

The script will:
1. Download the latest historical data (takes 30-60 seconds)
2. Calculate updated correlations for both time windows
3. Save new CSV files to the `output/` folder
4. Generate new PNG charts in the `charts/` folder

### No Coding Required!

All the tickers and date ranges are already configured in the script. You don't need to modify any code—just view the results or run the script to refresh the data!

---

### Questions or Issues?

If you encounter any problems:
1. Make sure you have Python 3 installed (`python3 --version`)
2. Check your internet connection (needed to download market data)
3. Reach out for help!
