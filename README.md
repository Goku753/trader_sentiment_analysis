# Trader Performance vs Market Sentiment Analysis

## Objective

The goal of this project is to analyze how Bitcoin market sentiment (Fear/Greed Index) relates to trader behavior and performance on Hyperliquid.  

We aim to uncover behavioral patterns that could inform smarter trading strategies.

---

## Datasets Used

1. **Bitcoin Market Sentiment (Fear/Greed Index)**
   - Columns: timestamp, value, classification, date
   - Provides daily market sentiment labels (Extreme Fear → Extreme Greed)

2. **Hyperliquid Historical Trader Data**
   - Includes: Account, Side, Size USD, Closed PnL, Timestamp IST, etc.
   - Contains trade-level performance data.

---

## Methodology

### 1. Data Cleaning
- Converted sentiment date column to datetime format.
- Converted trade timestamp (`Timestamp IST`) to proper datetime format.
- Created daily-level alignment using date.
- Renamed `Closed PnL` column for easier processing.
- Merged datasets on daily date.

### 2. Feature Engineering
Created the following metrics:
- Average PnL by sentiment
- Average daily PnL per trader
- Win rate (PnL > 0)
- Trade frequency per day
- Average position size (USD)
- Long/Short ratio

---

## Key Insights

### Insight 1: Traders Overtrade During Extreme Fear
Average trades per day during Extreme Fear (~1528) are significantly higher than during Greed (~260).  
This suggests panic-driven or emotional trading behavior during highly fearful markets.

---

### Insight 2: Profitability Is Higher During Fear Than Greed
Average daily PnL is higher during Fear (~5328) compared to Greed (~3318).  
This may indicate stronger mean-reversion or volatility-based opportunities during fearful conditions.

---

### Insight 3: Win Rate Peaks During Extreme Greed
Win rate is highest in Extreme Greed (~46%), suggesting that strong trend-following conditions improve trade success probability.

---

## Behavioral Observations

- Trade frequency increases dramatically during Extreme Fear.
- Position sizes are not significantly larger during Greed compared to Fear.
- Long/Short bias remains relatively balanced across sentiment regimes.

---

## Strategy Recommendations

### Strategy 1 – Control Overtrading in Extreme Fear
- Reduce trade frequency.
- Lower position size.
- Apply stricter risk management rules.
- Avoid emotionally driven entries.

---

### Strategy 2 – Trend-Following in Extreme Greed
- Allow slightly increased exposure.
- Favor momentum-based setups.
- Avoid mean-reversion strategies in strong trend environments.

---

## Conclusion

Market sentiment significantly influences trader behavior, especially trade frequency and profitability patterns.  

Extreme Fear periods show heightened activity and volatility, while Extreme Greed improves win rate but does not necessarily maximize daily profitability.

Understanding these behavioral shifts can help design adaptive trading strategies based on sentiment regimes.

---

## Files Included

- analysis.py → Complete analysis script
- fear_greed_index.csv → Sentiment dataset
- historical_data.csv → Trader dataset
- pnl_distribution.png → PnL distribution visualization
- trade_frequency.png → Trade activity visualization
- win_rate.png → Win rate comparison
