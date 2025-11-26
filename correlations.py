"""
Bitcoin and Stock Correlation Analysis
=======================================
This script analyzes the correlation between Bitcoin (BTC) and several stocks
that are known to have exposure to Bitcoin:
- MSTR (MicroStrategy)
- MARA (Marathon Digital)
- SMLR (Semler Scientific)

The script downloads price data, computes daily returns, calculates correlations
for different time windows, and generates visualizations.

No code changes needed - just run: python correlations.py
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
from datetime import datetime

# TODO: Future options-related analytics for Ramiz
# - Example: compute realized volatility (standard deviation of daily returns)
# - Example: compare volatility of BTC vs MARA vs MSTR vs SMLR
# - Example: simple starting point for thinking about options pricing and risk
# These are placeholders for future expansion once Ramiz is interested.

# ============================================================================
# Configuration - All settings are defined here
# ============================================================================

# The four assets we want to analyze
TICKERS = ["BTC-USD", "MSTR", "MARA", "SMLR"]

# Two time windows for comparison
DATE_WINDOWS = {
    "2020_2025": ("2020-01-01", "2025-11-25"),
    "2024_present": ("2024-01-01", "2025-11-25"),
}

# Pairs of assets we want to compare specifically
PAIRS = [
    ("MSTR", "BTC-USD"),
    ("MARA", "BTC-USD"),
    ("SMLR", "BTC-USD"),
    ("MSTR", "MARA"),
    ("MSTR", "SMLR"),
]

# Output directories
OUTPUT_DIR = "output"
CHARTS_DIR = "charts"


# ============================================================================
# Helper Functions
# ============================================================================

def download_prices(tickers, start_date, end_date):
    """
    Download historical adjusted close prices for a list of tickers.
    
    Parameters:
    - tickers: list of ticker symbols (e.g., ["BTC-USD", "MSTR"])
    - start_date: start date as string "YYYY-MM-DD"
    - end_date: end date as string "YYYY-MM-DD"
    
    Returns:
    - DataFrame with DatetimeIndex and one column per ticker
    """
    print(f"\nDownloading price data for {', '.join(tickers)}...")
    print(f"Date range: {start_date} to {end_date}")
    
    try:
        # Download data for all tickers at once
        data = yf.download(tickers, start=start_date, end=end_date, progress=False, auto_adjust=False)
        
        # Extract the 'Adj Close' column (adjusted closing prices)
        if len(tickers) == 1:
            # yfinance returns a different structure for single ticker
            prices = data[['Adj Close']].copy()
            prices.columns = tickers
        else:
            # Multi-ticker: data has multi-level columns
            if 'Adj Close' in data.columns.levels[0]:
                prices = data['Adj Close'].copy()
            else:
                # Fallback if structure is different
                prices = data['Close'].copy()
        
        # Remove any rows with missing data
        prices = prices.dropna()
        
        print(f"Successfully downloaded {len(prices)} days of data")
        return prices
    
    except Exception as e:
        print(f"\n❌ ERROR downloading data: {e}")
        print("Please check your internet connection and try again.")
        raise


def compute_daily_returns(price_df):
    """
    Compute daily percentage returns from price data.
    
    Parameters:
    - price_df: DataFrame with prices (one column per ticker)
    
    Returns:
    - DataFrame with daily returns (one column per ticker)
    """
    print("\nComputing daily percentage returns...")
    
    # Calculate percentage change from one day to the next
    returns = price_df.pct_change()
    
    # Remove the first row (which is NaN) and any other rows with missing data
    returns = returns.dropna()
    
    print(f"Computed returns for {len(returns)} days")
    return returns


def get_window_slice(df, start_date, end_date):
    """
    Extract a slice of the DataFrame for a specific date range.
    
    Parameters:
    - df: DataFrame with DatetimeIndex
    - start_date: start date as string "YYYY-MM-DD"
    - end_date: end date as string "YYYY-MM-DD"
    
    Returns:
    - DataFrame sliced to the specified date range
    """
    return df.loc[start_date:end_date]


def compute_pairwise_correlations(returns_df, pairs):
    """
    Compute Pearson correlations for specific pairs of assets.
    
    Parameters:
    - returns_df: DataFrame with returns (one column per ticker)
    - pairs: list of tuples, e.g., [("MSTR", "BTC-USD"), ...]
    
    Returns:
    - DataFrame with columns: asset_1, asset_2, pearson_corr
    """
    results = []
    
    for asset1, asset2 in pairs:
        # Calculate Pearson correlation coefficient
        corr = returns_df[asset1].corr(returns_df[asset2])
        results.append({
            "asset_1": asset1,
            "asset_2": asset2,
            "pearson_corr": corr
        })
    
    return pd.DataFrame(results)


def save_correlations_to_csv(df, filepath):
    """
    Save a correlation DataFrame to a CSV file.
    
    Parameters:
    - df: DataFrame to save
    - filepath: path where the CSV should be saved
    """
    df.to_csv(filepath, index=True)
    print(f"  → Saved to {filepath}")


def plot_normalized_prices_linear(prices_df, window_name, start_date, end_date):
    """
    Create a chart showing normalized prices (linear scale).
    All prices start at 1.0 for easy comparison.
    
    Parameters:
    - prices_df: DataFrame with price data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_prices = get_window_slice(prices_df, start_date, end_date)
    
    # Normalize: divide each series by its first value
    normalized = window_prices / window_prices.iloc[0]
    
    # Create the plot
    plt.figure(figsize=(12, 6))
    for ticker in normalized.columns:
        plt.plot(normalized.index, normalized[ticker], label=ticker, linewidth=2)
    
    plt.title(f"Normalized Price Performance ({start_date} to {end_date})", fontsize=14, fontweight='bold')
    plt.xlabel("Date", fontsize=12)
    plt.ylabel("Normalized Price (Start = 1.0)", fontsize=12)
    plt.legend(loc='best', fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    # Save the chart
    filename = f"{CHARTS_DIR}/normalized_prices_linear_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_normalized_prices_log(prices_df, window_name, start_date, end_date):
    """
    Create a chart showing normalized prices (log scale).
    Log scale is useful for comparing percentage changes visually.
    
    Parameters:
    - prices_df: DataFrame with price data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_prices = get_window_slice(prices_df, start_date, end_date)
    
    # Normalize: divide each series by its first value
    normalized = window_prices / window_prices.iloc[0]
    
    # Create the plot with log scale
    plt.figure(figsize=(12, 6))
    for ticker in normalized.columns:
        plt.plot(normalized.index, normalized[ticker], label=ticker, linewidth=2)
    
    plt.yscale('log')  # Set y-axis to logarithmic scale
    plt.title(f"Normalized Price Performance - Log Scale ({start_date} to {end_date})", fontsize=14, fontweight='bold')
    plt.xlabel("Date", fontsize=12)
    plt.ylabel("Normalized Price (Start = 1.0, Log Scale)", fontsize=12)
    plt.legend(loc='best', fontsize=10)
    plt.grid(True, alpha=0.3, which='both')
    plt.tight_layout()
    
    # Save the chart
    filename = f"{CHARTS_DIR}/normalized_prices_log_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_scatter_with_corr(returns_df, asset1, asset2, window_name, start_date, end_date):
    """
    Create a scatter plot of daily returns for two assets.
    Shows the correlation coefficient in the title.
    
    Parameters:
    - returns_df: DataFrame with returns data
    - asset1: first asset ticker (x-axis)
    - asset2: second asset ticker (y-axis)
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Calculate correlation
    corr = window_returns[asset1].corr(window_returns[asset2])
    
    # Create scatter plot
    plt.figure(figsize=(8, 8))
    plt.scatter(window_returns[asset1], window_returns[asset2], alpha=0.5, s=20)
    
    plt.title(f"{asset2} vs {asset1} Daily Returns ({start_date} to {end_date})\nCorrelation = {corr:.3f}", 
              fontsize=12, fontweight='bold')
    plt.xlabel(f"{asset1} Daily Return", fontsize=11)
    plt.ylabel(f"{asset2} Daily Return", fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5, alpha=0.3)
    plt.axvline(x=0, color='k', linestyle='-', linewidth=0.5, alpha=0.3)
    plt.tight_layout()
    
    # Save the chart with descriptive filename
    safe_name1 = asset1.replace("-", "_")
    safe_name2 = asset2.replace("-", "_")
    filename = f"{CHARTS_DIR}/scatter_{safe_name2}_vs_{safe_name1}_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_volatility_comparison(returns_df, window_name, start_date, end_date):
    """
    Create a bar chart comparing the volatility (annualized standard deviation) of each asset.
    Volatility is a measure of risk - higher volatility means more price swings.
    This is critical for understanding options pricing and risk management.
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Calculate annualized volatility (std dev * sqrt(252 trading days))
    volatilities = window_returns.std() * np.sqrt(252)
    
    # Sort by volatility for better visualization
    volatilities = volatilities.sort_values(ascending=False)
    
    # Create bar chart
    plt.figure(figsize=(10, 6))
    colors = ['#FF6B6B' if vol > 1.0 else '#4ECDC4' for vol in volatilities]
    bars = plt.bar(range(len(volatilities)), volatilities.values, color=colors, alpha=0.7, edgecolor='black')
    
    # Add value labels on bars
    for i, (ticker, vol) in enumerate(volatilities.items()):
        plt.text(i, vol + 0.02, f'{vol:.1%}', ha='center', va='bottom', fontweight='bold')
    
    plt.xticks(range(len(volatilities)), volatilities.index, fontsize=11)
    plt.ylabel('Annualized Volatility (Standard Deviation)', fontsize=11)
    plt.title(f'Volatility Comparison: Risk Level of Each Asset ({start_date} to {end_date})\n' +
              'Higher volatility = More price swings = Higher risk (and potential options premiums)',
              fontsize=12, fontweight='bold')
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/volatility_comparison_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_return_distributions(returns_df, window_name, start_date, end_date):
    """
    Create histograms showing the distribution of daily returns for each asset.
    This shows if returns are normally distributed or have 'fat tails' (extreme moves).
    Important for understanding risk of extreme losses or gains.
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Create 2x2 subplot grid
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    axes = axes.flatten()
    
    for i, ticker in enumerate(window_returns.columns):
        ax = axes[i]
        returns_data = window_returns[ticker]
        
        # Create histogram
        n, bins, patches = ax.hist(returns_data, bins=50, alpha=0.7, color='steelblue', edgecolor='black')
        
        # Add mean and median lines
        mean_val = returns_data.mean()
        median_val = returns_data.median()
        ax.axvline(mean_val, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2%}')
        ax.axvline(median_val, color='green', linestyle='--', linewidth=2, label=f'Median: {median_val:.2%}')
        
        # Calculate statistics
        std_val = returns_data.std()
        skew_val = returns_data.skew()
        
        ax.set_xlabel('Daily Return', fontsize=10)
        ax.set_ylabel('Frequency (Number of Days)', fontsize=10)
        ax.set_title(f'{ticker} - Daily Return Distribution\n' +
                     f'Std Dev: {std_val:.2%} | Skewness: {skew_val:.2f}',
                     fontsize=11, fontweight='bold')
        ax.legend(loc='upper right', fontsize=9)
        ax.grid(True, alpha=0.3)
    
    fig.suptitle(f'Return Distribution Analysis ({start_date} to {end_date})\n' +
                 'Shows how often each asset has positive vs negative days, and frequency of extreme moves',
                 fontsize=13, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/return_distributions_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_correlation_heatmap(returns_df, window_name, start_date, end_date):
    """
    Create a color-coded heatmap showing correlations between all assets.
    Red = strong positive correlation, Blue = negative correlation, White = no correlation.
    Makes it easy to see relationships at a glance.
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Calculate correlation matrix
    corr_matrix = window_returns.corr()
    
    # Create heatmap
    fig, ax = plt.subplots(figsize=(10, 8))
    im = ax.imshow(corr_matrix, cmap='RdYlBu_r', vmin=-1, vmax=1, aspect='auto')
    
    # Set ticks and labels
    ax.set_xticks(range(len(corr_matrix.columns)))
    ax.set_yticks(range(len(corr_matrix.columns)))
    ax.set_xticklabels(corr_matrix.columns, fontsize=11)
    ax.set_yticklabels(corr_matrix.columns, fontsize=11)
    
    # Rotate x labels
    plt.setp(ax.get_xticklabels(), rotation=45, ha='right', rotation_mode='anchor')
    
    # Add correlation values as text
    for i in range(len(corr_matrix)):
        for j in range(len(corr_matrix)):
            text = ax.text(j, i, f'{corr_matrix.iloc[i, j]:.2f}',
                          ha='center', va='center', color='black', fontsize=10, fontweight='bold')
    
    # Add colorbar
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('Correlation Coefficient', rotation=270, labelpad=20, fontsize=11)
    
    ax.set_title(f'Correlation Heatmap: How Closely Do Assets Move Together? ({start_date} to {end_date})\n' +
                 'Red = Strong positive correlation | White = No correlation | Blue = Negative correlation',
                 fontsize=12, fontweight='bold', pad=20)
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/correlation_heatmap_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_beta_to_bitcoin(returns_df, window_name, start_date, end_date):
    """
    Calculate and plot Beta coefficients relative to Bitcoin.
    Beta shows how much an asset moves relative to Bitcoin:
    - Beta = 1.0 means it moves exactly with Bitcoin
    - Beta > 1.0 means it's more volatile than Bitcoin (amplified moves)
    - Beta < 1.0 means it's less volatile than Bitcoin (dampened moves)
    This is crucial for understanding leverage and hedging strategies.
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    btc_returns = window_returns['BTC-USD']
    betas = {}
    
    # Calculate beta for each stock (excluding BTC itself)
    for ticker in window_returns.columns:
        if ticker != 'BTC-USD':
            # Beta = Covariance(stock, BTC) / Variance(BTC)
            covariance = window_returns[ticker].cov(btc_returns)
            btc_variance = btc_returns.var()
            beta = covariance / btc_variance
            betas[ticker] = beta
    
    # Sort by beta
    betas = dict(sorted(betas.items(), key=lambda x: x[1], reverse=True))
    
    # Create bar chart
    plt.figure(figsize=(10, 6))
    colors = ['#E74C3C' if beta > 1.0 else '#3498DB' for beta in betas.values()]
    bars = plt.bar(range(len(betas)), list(betas.values()), color=colors, alpha=0.7, edgecolor='black')
    
    # Add value labels on bars
    for i, (ticker, beta) in enumerate(betas.items()):
        plt.text(i, beta + 0.05, f'{beta:.2f}', ha='center', va='bottom', fontweight='bold', fontsize=11)
    
    # Add horizontal line at Beta = 1.0
    plt.axhline(y=1.0, color='black', linestyle='--', linewidth=2, label='Beta = 1.0 (Moves with BTC)')
    
    plt.xticks(range(len(betas)), betas.keys(), fontsize=11)
    plt.ylabel('Beta Coefficient (Relative to BTC-USD)', fontsize=11)
    plt.title(f'Beta to Bitcoin: How Much Does Each Stock Move When Bitcoin Moves? ({start_date} to {end_date})\n' +
              'Beta > 1.0 = More volatile than BTC | Beta < 1.0 = Less volatile than BTC',
              fontsize=12, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/beta_to_bitcoin_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_risk_return_scatter(returns_df, window_name, start_date, end_date):
    """
    Create a risk-return scatter plot showing the trade-off between risk and return.
    X-axis = Risk (volatility), Y-axis = Return (average daily return annualized).
    Assets in the upper-left are ideal (high return, low risk).
    Assets in the lower-right are undesirable (low return, high risk).
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Calculate metrics for each asset
    metrics = {}
    for ticker in window_returns.columns:
        avg_return = window_returns[ticker].mean() * 252  # Annualized
        volatility = window_returns[ticker].std() * np.sqrt(252)  # Annualized
        sharpe_ratio = avg_return / volatility if volatility > 0 else 0
        metrics[ticker] = {
            'return': avg_return,
            'volatility': volatility,
            'sharpe': sharpe_ratio
        }
    
    # Create scatter plot
    plt.figure(figsize=(12, 8))
    
    for ticker, data in metrics.items():
        plt.scatter(data['volatility'], data['return'], s=300, alpha=0.6, edgecolor='black', linewidth=2)
        plt.annotate(ticker, (data['volatility'], data['return']), 
                    fontsize=12, fontweight='bold', ha='center', va='center')
    
    # Add quadrant lines
    avg_vol = np.mean([m['volatility'] for m in metrics.values()])
    avg_ret = np.mean([m['return'] for m in metrics.values()])
    plt.axvline(avg_vol, color='gray', linestyle='--', linewidth=1, alpha=0.5)
    plt.axhline(avg_ret, color='gray', linestyle='--', linewidth=1, alpha=0.5)
    
    # Add annotations for quadrants
    xlim = plt.xlim()
    ylim = plt.ylim()
    plt.text(xlim[0] + (xlim[1] - xlim[0]) * 0.05, ylim[1] - (ylim[1] - ylim[0]) * 0.05, 
             'Best:\nHigh Return\nLow Risk', fontsize=9, ha='left', va='top', 
             bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.3))
    plt.text(xlim[1] - (xlim[1] - xlim[0]) * 0.05, ylim[0] + (ylim[1] - ylim[0]) * 0.05, 
             'Worst:\nLow Return\nHigh Risk', fontsize=9, ha='right', va='bottom',
             bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.3))
    
    plt.xlabel('Risk: Annualized Volatility (Standard Deviation)', fontsize=11)
    plt.ylabel('Return: Annualized Average Daily Return', fontsize=11)
    plt.title(f'Risk vs Return Analysis ({start_date} to {end_date})\n' +
              'Shows the trade-off between risk (volatility) and reward (returns) for each asset',
              fontsize=12, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/risk_return_scatter_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_rolling_volatility(returns_df, prices_df, window_name, start_date, end_date):
    """
    Shows how volatility changes over time using a rolling window.
    CRITICAL for options traders: shows when options are cheap vs expensive.
    High volatility = expensive options, Low volatility = cheap options.
    
    Parameters:
    - returns_df: DataFrame with returns data
    - prices_df: DataFrame with price data (for date range)
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Calculate 30-day rolling volatility (annualized)
    rolling_vol = window_returns.rolling(window=30).std() * np.sqrt(252)
    
    # Create the plot
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    axes = axes.flatten()
    
    for i, ticker in enumerate(window_returns.columns):
        ax = axes[i]
        vol_data = rolling_vol[ticker].dropna()
        
        # Plot rolling volatility
        ax.plot(vol_data.index, vol_data.values, linewidth=2, color='steelblue')
        ax.fill_between(vol_data.index, vol_data.values, alpha=0.3, color='steelblue')
        
        # Add mean line
        mean_vol = vol_data.mean()
        ax.axhline(mean_vol, color='red', linestyle='--', linewidth=2, label=f'Average: {mean_vol:.1%}')
        
        # Add percentile bands
        vol_75 = vol_data.quantile(0.75)
        vol_25 = vol_data.quantile(0.25)
        ax.axhline(vol_75, color='orange', linestyle=':', linewidth=1.5, alpha=0.7, label=f'75th %ile: {vol_75:.1%}')
        ax.axhline(vol_25, color='green', linestyle=':', linewidth=1.5, alpha=0.7, label=f'25th %ile: {vol_25:.1%}')
        
        # Current volatility
        current_vol = vol_data.iloc[-1]
        ax.scatter(vol_data.index[-1], current_vol, s=100, color='red', zorder=5, 
                  label=f'Current: {current_vol:.1%}')
        
        ax.set_title(f'{ticker} - 30-Day Rolling Volatility\nCurrent vol is {"HIGH" if current_vol > mean_vol else "LOW"} vs average',
                    fontsize=11, fontweight='bold')
        ax.set_xlabel('Date', fontsize=10)
        ax.set_ylabel('Annualized Volatility', fontsize=10)
        ax.legend(loc='best', fontsize=9)
        ax.grid(True, alpha=0.3)
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.0%}'))
    
    fig.suptitle(f'Rolling Volatility Over Time ({start_date} to {end_date})\n' +
                 'For OPTIONS: High volatility = Expensive options | Low volatility = Cheap options',
                 fontsize=13, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/rolling_volatility_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_maximum_drawdown(prices_df, window_name, start_date, end_date):
    """
    Shows the largest peak-to-trough decline for each asset.
    Critical for understanding worst-case scenarios and position sizing.
    Helps determine if/when protective puts would have been valuable.
    
    Parameters:
    - prices_df: DataFrame with price data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_prices = get_window_slice(prices_df, start_date, end_date)
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    axes = axes.flatten()
    
    drawdown_stats = {}
    
    for i, ticker in enumerate(window_prices.columns):
        ax = axes[i]
        prices = window_prices[ticker]
        
        # Calculate running maximum
        running_max = prices.expanding().max()
        
        # Calculate drawdown (current price vs running max)
        drawdown = (prices - running_max) / running_max
        
        # Store stats
        max_drawdown = drawdown.min()
        max_dd_date = drawdown.idxmin()
        drawdown_stats[ticker] = {
            'max_drawdown': max_drawdown,
            'max_dd_date': max_dd_date
        }
        
        # Plot drawdown
        ax.fill_between(drawdown.index, drawdown.values, 0, alpha=0.5, color='red', label='Drawdown')
        ax.plot(drawdown.index, drawdown.values, linewidth=2, color='darkred')
        
        # Highlight maximum drawdown
        ax.scatter(max_dd_date, max_drawdown, s=200, color='black', zorder=5, marker='v',
                  label=f'Max DD: {max_drawdown:.1%}')
        ax.axhline(max_drawdown, color='black', linestyle='--', linewidth=1, alpha=0.5)
        
        ax.set_title(f'{ticker} - Maximum Drawdown: {max_drawdown:.1%}\nOccurred on {max_dd_date.strftime("%Y-%m-%d")}',
                    fontsize=11, fontweight='bold')
        ax.set_xlabel('Date', fontsize=10)
        ax.set_ylabel('Drawdown from Peak', fontsize=10)
        ax.legend(loc='lower left', fontsize=9)
        ax.grid(True, alpha=0.3)
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.0%}'))
        ax.set_ylim([min(max_drawdown * 1.1, -0.05), 0.05])
    
    fig.suptitle(f'Maximum Drawdown Analysis ({start_date} to {end_date})\n' +
                 'Shows worst peak-to-trough losses. Protective puts would have helped during these periods.',
                 fontsize=13, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/maximum_drawdown_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_volatility_percentile(returns_df, window_name, start_date, end_date):
    """
    Shows where current volatility ranks relative to historical volatility.
    ESSENTIAL for timing options trades:
    - High percentile (>75%) = Vol is expensive, consider SELLING options
    - Low percentile (<25%) = Vol is cheap, consider BUYING options
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Calculate 30-day rolling volatility
    rolling_vol = window_returns.rolling(window=30).std() * np.sqrt(252)
    
    # Calculate current percentile for each ticker
    percentiles = {}
    for ticker in window_returns.columns:
        vol_data = rolling_vol[ticker].dropna()
        current_vol = vol_data.iloc[-1]
        percentile = (vol_data < current_vol).sum() / len(vol_data) * 100
        percentiles[ticker] = {
            'percentile': percentile,
            'current_vol': current_vol
        }
    
    # Sort by percentile
    sorted_tickers = sorted(percentiles.keys(), key=lambda x: percentiles[x]['percentile'], reverse=True)
    
    # Create bar chart
    plt.figure(figsize=(12, 7))
    
    colors = []
    for ticker in sorted_tickers:
        pct = percentiles[ticker]['percentile']
        if pct >= 75:
            colors.append('#E74C3C')  # Red - expensive
        elif pct <= 25:
            colors.append('#2ECC71')  # Green - cheap
        else:
            colors.append('#F39C12')  # Orange - neutral
    
    bars = plt.bar(range(len(sorted_tickers)), 
                   [percentiles[t]['percentile'] for t in sorted_tickers],
                   color=colors, alpha=0.7, edgecolor='black', linewidth=2)
    
    # Add value labels
    for i, ticker in enumerate(sorted_tickers):
        pct = percentiles[ticker]['percentile']
        vol = percentiles[ticker]['current_vol']
        plt.text(i, pct + 2, f'{pct:.0f}%\n({vol:.0%} vol)', 
                ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    # Add reference lines
    plt.axhline(75, color='red', linestyle='--', linewidth=2, alpha=0.7, label='75th %ile - Options EXPENSIVE')
    plt.axhline(50, color='gray', linestyle='--', linewidth=1, alpha=0.5, label='50th %ile - Average')
    plt.axhline(25, color='green', linestyle='--', linewidth=2, alpha=0.7, label='25th %ile - Options CHEAP')
    
    plt.xticks(range(len(sorted_tickers)), sorted_tickers, fontsize=11)
    plt.ylabel('Volatility Percentile Rank (%)', fontsize=11)
    plt.title(f'Current Volatility Percentile Rank ({start_date} to {end_date})\n' +
              'Red (>75%) = Options expensive, consider SELLING | Green (<25%) = Options cheap, consider BUYING',
              fontsize=12, fontweight='bold')
    plt.ylim([0, 105])
    plt.legend(loc='upper right', fontsize=10)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/volatility_percentile_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_bitcoin_move_comparison(returns_df, window_name, start_date, end_date):
    """
    Shows how much each stock moves when Bitcoin moves.
    Makes the leverage/beta effect intuitive and concrete.
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    btc_returns = window_returns['BTC-USD']
    
    # Categorize Bitcoin moves
    btc_big_up = btc_returns > 0.05    # BTC up >5%
    btc_up = (btc_returns > 0) & (btc_returns <= 0.05)  # BTC up 0-5%
    btc_down = (btc_returns < 0) & (btc_returns >= -0.05)  # BTC down 0-5%
    btc_big_down = btc_returns < -0.05  # BTC down >5%
    
    # Calculate average stock moves for each BTC category
    categories = ['BTC >+5%', 'BTC 0-5%', 'BTC 0-5%↓', 'BTC <-5%']
    conditions = [btc_big_up, btc_up, btc_down, btc_big_down]
    
    stock_tickers = [t for t in window_returns.columns if t != 'BTC-USD']
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    x = np.arange(len(categories))
    width = 0.2
    
    for i, ticker in enumerate(stock_tickers):
        avg_moves = []
        for condition in conditions:
            if condition.sum() > 0:
                avg_move = window_returns[ticker][condition].mean()
                avg_moves.append(avg_move)
            else:
                avg_moves.append(0)
        
        offset = width * (i - len(stock_tickers)/2 + 0.5)
        bars = ax.bar(x + offset, avg_moves, width, label=ticker, alpha=0.8, edgecolor='black')
        
        # Add value labels on bars
        for j, (bar, val) in enumerate(zip(bars, avg_moves)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{val:.1%}', ha='center', va='bottom' if val >= 0 else 'top',
                   fontsize=8, fontweight='bold')
    
    ax.set_xlabel('Bitcoin Price Movement', fontsize=11, fontweight='bold')
    ax.set_ylabel('Average Stock Return on Those Days', fontsize=11, fontweight='bold')
    ax.set_title(f'How Much Do Stocks Move When Bitcoin Moves? ({start_date} to {end_date})\n' +
                 'Shows the leverage effect: When BTC moves, these stocks often move MORE',
                 fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=10)
    ax.legend(loc='best', fontsize=10)
    ax.axhline(0, color='black', linestyle='-', linewidth=0.8)
    ax.grid(True, alpha=0.3, axis='y')
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.0%}'))
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/bitcoin_move_comparison_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_win_rate_analysis(returns_df, window_name, start_date, end_date):
    """
    Shows percentage of profitable days and average win/loss amounts.
    Critical for understanding odds of directional bets (buying calls/puts).
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Calculate win rate and avg win/loss for each ticker
    win_rates = {}
    avg_wins = {}
    avg_losses = {}
    
    for ticker in window_returns.columns:
        returns = window_returns[ticker]
        
        # Win rate
        win_rate = (returns > 0).sum() / len(returns) * 100
        win_rates[ticker] = win_rate
        
        # Average win and loss
        wins = returns[returns > 0]
        losses = returns[returns < 0]
        avg_wins[ticker] = wins.mean() if len(wins) > 0 else 0
        avg_losses[ticker] = losses.mean() if len(losses) > 0 else 0
    
    # Sort by win rate
    sorted_tickers = sorted(win_rates.keys(), key=lambda x: win_rates[x], reverse=True)
    
    # Plot 1: Win Rate
    colors1 = ['#2ECC71' if wr >= 50 else '#E74C3C' for wr in [win_rates[t] for t in sorted_tickers]]
    bars1 = ax1.bar(range(len(sorted_tickers)), [win_rates[t] for t in sorted_tickers],
                    color=colors1, alpha=0.7, edgecolor='black', linewidth=2)
    
    for i, ticker in enumerate(sorted_tickers):
        wr = win_rates[ticker]
        ax1.text(i, wr + 1, f'{wr:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)
    
    ax1.axhline(50, color='black', linestyle='--', linewidth=2, label='50% (Coin Flip)')
    ax1.set_xticks(range(len(sorted_tickers)))
    ax1.set_xticklabels(sorted_tickers, fontsize=11)
    ax1.set_ylabel('Win Rate (% of Days with Positive Returns)', fontsize=11)
    ax1.set_title('Win Rate: How Often Does Each Asset Have a Positive Day?\n' +
                  'Green = Better than 50/50 | Red = Worse than 50/50',
                  fontsize=11, fontweight='bold')
    ax1.set_ylim([0, 65])
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Plot 2: Average Win vs Average Loss
    x = np.arange(len(sorted_tickers))
    width = 0.35
    
    bars2a = ax2.bar(x - width/2, [avg_wins[t] * 100 for t in sorted_tickers],
                     width, label='Avg Win', color='#2ECC71', alpha=0.7, edgecolor='black', linewidth=2)
    bars2b = ax2.bar(x + width/2, [avg_losses[t] * 100 for t in sorted_tickers],
                     width, label='Avg Loss', color='#E74C3C', alpha=0.7, edgecolor='black', linewidth=2)
    
    # Add value labels
    for bars in [bars2a, bars2b]:
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}%', ha='center', va='bottom' if height >= 0 else 'top',
                    fontsize=9, fontweight='bold')
    
    ax2.set_xticks(x)
    ax2.set_xticklabels(sorted_tickers, fontsize=11)
    ax2.set_ylabel('Average Return (%)', fontsize=11)
    ax2.set_title('Average Win vs Average Loss\n' +
                  'Shows typical gains on up days vs typical losses on down days',
                  fontsize=11, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.axhline(0, color='black', linestyle='-', linewidth=0.8)
    ax2.grid(True, alpha=0.3, axis='y')
    
    fig.suptitle(f'Win Rate & Risk/Reward Analysis ({start_date} to {end_date})\n' +
                 'For OPTIONS: High win rate + bigger wins = better for buying calls/puts',
                 fontsize=13, fontweight='bold')
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/win_rate_analysis_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_volatility_term_structure(returns_df, window_name, start_date, end_date):
    """
    Shows 30-day, 60-day, and 90-day rolling volatility side by side.
    Helps choose option expiration dates - some time frames are more stable.
    
    Parameters:
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Calculate different rolling volatilities
    windows = [30, 60, 90]
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    axes = axes.flatten()
    
    for i, ticker in enumerate(window_returns.columns):
        ax = axes[i]
        
        for window_days in windows:
            rolling_vol = window_returns[ticker].rolling(window=window_days).std() * np.sqrt(252)
            rolling_vol = rolling_vol.dropna()
            
            ax.plot(rolling_vol.index, rolling_vol.values, 
                   linewidth=2, label=f'{window_days}-day', alpha=0.7)
        
        ax.set_title(f'{ticker} - Volatility Term Structure', fontsize=11, fontweight='bold')
        ax.set_xlabel('Date', fontsize=10)
        ax.set_ylabel('Annualized Volatility', fontsize=10)
        ax.legend(loc='best', fontsize=9)
        ax.grid(True, alpha=0.3)
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.0%}'))
    
    fig.suptitle(f'Volatility Term Structure ({start_date} to {end_date})\n' +
                 'For OPTIONS: Helps choose expiration dates. Longer windows = smoother, more stable volatility estimates',
                 fontsize=13, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/volatility_term_structure_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def plot_options_strategy_backtest(prices_df, returns_df, window_name, start_date, end_date):
    """
    Backtest simple options strategies vs just holding the stock.
    Makes options strategies CONCRETE instead of abstract.
    
    Strategies simulated:
    1. Buy & Hold (baseline)
    2. Covered Calls (own stock, sell monthly calls at 105% of price)
    3. Protective Puts (own stock, buy monthly puts at 95% of price)
    
    Parameters:
    - prices_df: DataFrame with price data
    - returns_df: DataFrame with returns data
    - window_name: name of the window (for filename)
    - start_date: start date for title
    - end_date: end date for title
    """
    # Slice to the specific window
    window_prices = get_window_slice(prices_df, start_date, end_date)
    window_returns = get_window_slice(returns_df, start_date, end_date)
    
    # Focus on stocks only (not BTC) for options strategies
    stock_tickers = [t for t in window_prices.columns if t != 'BTC-USD']
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    axes = axes.flatten()
    
    for idx, ticker in enumerate(stock_tickers + ['BTC-USD']):
        ax = axes[idx]
        prices = window_prices[ticker]
        returns = window_returns[ticker]
        
        # Align prices with returns (returns is shorter due to pct_change dropping first row)
        aligned_prices = prices[prices.index.isin(returns.index)]
        
        # Normalize prices to start at 100
        normalized_prices = aligned_prices / aligned_prices.iloc[0] * 100
        
        # Simulate Covered Calls (simplified)
        # Assumption: Sell monthly calls, collect ~2% premium, cap gains at 5% per month
        covered_call_value = [100]
        for i in range(1, len(returns)):
            monthly_return = returns.iloc[i]
            # If stock goes up more than 5%, gain is capped at 5% but we keep the 2% premium
            if monthly_return > 0.05:
                actual_return = 0.05 + 0.02  # Capped gain + premium
            # If stock goes down, loss is reduced by 2% premium
            elif monthly_return < 0:
                actual_return = monthly_return + 0.02  # Loss reduced by premium
            else:
                actual_return = monthly_return + 0.02  # Normal gain + premium
            
            covered_call_value.append(covered_call_value[-1] * (1 + actual_return))
        
        # Simulate Protective Puts (simplified)
        # Assumption: Buy monthly puts, pay ~2% premium, floor losses at -5% per month
        protective_put_value = [100]
        for i in range(1, len(returns)):
            monthly_return = returns.iloc[i]
            # If stock goes down more than 5%, loss is floored at 5% but we paid 2% premium
            if monthly_return < -0.05:
                actual_return = -0.05 - 0.02  # Floored loss - premium cost
            # If stock goes up, gain is reduced by 2% premium cost
            elif monthly_return > 0:
                actual_return = monthly_return - 0.02  # Gain reduced by premium
            else:
                actual_return = monthly_return - 0.02  # Normal loss - premium
            
            protective_put_value.append(protective_put_value[-1] * (1 + actual_return))
        
        # Plot all strategies
        ax.plot(normalized_prices.index, normalized_prices.values, 
               linewidth=2.5, label='Buy & Hold', color='blue', alpha=0.8)
        ax.plot(normalized_prices.index, covered_call_value, 
               linewidth=2.5, label='Covered Calls', color='green', alpha=0.8, linestyle='--')
        ax.plot(normalized_prices.index, protective_put_value, 
               linewidth=2.5, label='Protective Puts', color='red', alpha=0.8, linestyle=':')
        
        # Calculate final values
        final_buy_hold = normalized_prices.iloc[-1]
        final_covered_call = covered_call_value[-1]
        final_protective_put = protective_put_value[-1]
        
        ax.set_title(f'{ticker} Options Strategies Comparison\n' +
                    f'Buy&Hold: ${final_buy_hold:.0f} | Covered Calls: ${final_covered_call:.0f} | Protective Puts: ${final_protective_put:.0f}',
                    fontsize=10, fontweight='bold')
        ax.set_xlabel('Date', fontsize=9)
        ax.set_ylabel('Portfolio Value (Started at $100)', fontsize=9)
        ax.legend(loc='best', fontsize=9)
        ax.grid(True, alpha=0.3)
    
    fig.suptitle(f'Simple Options Strategy Backtests ({start_date} to {end_date})\n' +
                 'Covered Calls = Earn income, cap upside | Protective Puts = Buy insurance, pay premium\n' +
                 'NOTE: Simplified simulation - actual results depend on strike prices, timing, and market conditions',
                 fontsize=12, fontweight='bold', y=0.98)
    plt.tight_layout()
    
    filename = f"{CHARTS_DIR}/options_strategy_backtest_{window_name}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"  → Saved to {filename}")


def ensure_directories_exist():
    """
    Create output and charts directories if they don't exist.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(CHARTS_DIR, exist_ok=True)


def print_separator(title):
    """
    Print a nice separator with a title for console output.
    """
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


# ============================================================================
# Main Function - This orchestrates the entire analysis
# ============================================================================

def main():
    """
    Main function that runs the complete analysis.
    Downloads data, computes correlations, generates charts.
    """
    print("\n" + "=" * 70)
    print("  Bitcoin & Stock Correlation Analysis")
    print("  Analyzing: BTC-USD, MSTR, MARA, SMLR")
    print("=" * 70)
    
    # Step 1: Create output directories
    print("\n[Step 1] Creating output directories...")
    ensure_directories_exist()
    print(f"  → {OUTPUT_DIR}/ and {CHARTS_DIR}/ ready")
    
    # Step 2: Download price data
    print("\n[Step 2] Downloading price data...")
    try:
        # Download data for the full date range (2020-2025)
        # We'll slice it later for different windows
        full_start = "2020-01-01"
        full_end = "2025-11-25"
        prices = download_prices(TICKERS, full_start, full_end)
    except Exception as e:
        print("\n❌ Failed to download data. Exiting.")
        return
    
    # Step 3: Compute daily returns
    print("\n[Step 3] Computing daily returns...")
    returns = compute_daily_returns(prices)
    
    # Step 4 & 5: Analyze each time window
    for window_name, (start_date, end_date) in DATE_WINDOWS.items():
        print_separator(f"Analyzing Window: {start_date} to {end_date}")
        
        # Slice returns and prices for this window
        window_returns = get_window_slice(returns, start_date, end_date)
        window_prices = get_window_slice(prices, start_date, end_date)
        
        print(f"\nData points in this window: {len(window_returns)} days")
        
        # --- Compute pairwise correlations ---
        print(f"\n[Pairwise Correlations]")
        pairwise_corr = compute_pairwise_correlations(window_returns, PAIRS)
        print(pairwise_corr.to_string(index=False))
        
        # Save pairwise correlations to CSV
        pairwise_file = f"{OUTPUT_DIR}/pairwise_correlations_{window_name}.csv"
        save_correlations_to_csv(pairwise_corr, pairwise_file)
        
        # --- Compute full correlation matrix ---
        print(f"\n[Full Correlation Matrix]")
        matrix_corr = window_returns.corr()
        print(matrix_corr)
        
        # Save correlation matrix to CSV
        matrix_file = f"{OUTPUT_DIR}/matrix_correlations_{window_name}.csv"
        save_correlations_to_csv(matrix_corr, matrix_file)
        
        # --- Generate charts ---
        print(f"\n[Generating Charts]")
        
        # Normalized price charts (linear and log)
        print("  Creating normalized price charts...")
        plot_normalized_prices_linear(prices, window_name, start_date, end_date)
        plot_normalized_prices_log(prices, window_name, start_date, end_date)
        
        # Scatter plots for each pair
        print("  Creating scatter plots...")
        for asset1, asset2 in PAIRS:
            plot_scatter_with_corr(returns, asset1, asset2, window_name, start_date, end_date)
        
        # Advanced analytics charts
        print("  Creating advanced analytics charts...")
        plot_volatility_comparison(returns, window_name, start_date, end_date)
        plot_return_distributions(returns, window_name, start_date, end_date)
        plot_correlation_heatmap(returns, window_name, start_date, end_date)
        plot_beta_to_bitcoin(returns, window_name, start_date, end_date)
        plot_risk_return_scatter(returns, window_name, start_date, end_date)
        
        # Options-focused charts
        print("  Creating options analysis charts...")
        plot_rolling_volatility(returns, prices, window_name, start_date, end_date)
        plot_maximum_drawdown(prices, window_name, start_date, end_date)
        plot_volatility_percentile(returns, window_name, start_date, end_date)
        plot_bitcoin_move_comparison(returns, window_name, start_date, end_date)
        plot_win_rate_analysis(returns, window_name, start_date, end_date)
        plot_volatility_term_structure(returns, window_name, start_date, end_date)
        plot_options_strategy_backtest(prices, returns, window_name, start_date, end_date)
    
    # Final summary
    print_separator("Analysis Complete!")
    print("\n✅ All correlations computed and saved to CSV files in output/")
    print("✅ All charts generated and saved as PNG files in charts/")
    print("\nYou can now:")
    print("  - Open the output/ folder to view correlation data")
    print("  - Open the charts/ folder to view visualizations")
    print("  - Share these files with anyone interested in the analysis")
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# Entry Point
# ============================================================================

if __name__ == "__main__":
    main()

