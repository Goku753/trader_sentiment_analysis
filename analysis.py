import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Loading datasets...")

# Load datasets
sentiment = pd.read_csv("fear_greed_index.csv")
trades = pd.read_csv("historical_data.csv")

print("Sentiment Shape:", sentiment.shape)
print("Trades Shape:", trades.shape)

print("\nSentiment Columns:", sentiment.columns)
print("Trades Columns:", trades.columns)

# ----------------------------------
# SENTIMENT DATE PROCESSING
# ----------------------------------

sentiment['date'] = pd.to_datetime(sentiment['date']).dt.date

# ----------------------------------
# TRADES DATE PROCESSING
# ----------------------------------

trades['Timestamp IST'] = pd.to_datetime(
    trades['Timestamp IST'],
    format="%d-%m-%Y %H:%M",
    errors="coerce"
)
trades['date'] = trades['Timestamp IST'].dt.date

# ----------------------------------
# CLEAN COLUMN NAMES
# ----------------------------------

# Rename Closed PnL column (remove space issue)
trades.rename(columns={'Closed PnL': 'closedPnL'}, inplace=True)

# ----------------------------------
# MERGE DATASETS
# ----------------------------------

merged = trades.merge(
    sentiment[['date', 'classification']],
    on='date',
    how='left'
)

print("\nMerged Shape:", merged.shape)

# ----------------------------------
# BASIC ANALYSIS
# ----------------------------------

print("\nAverage PnL by Sentiment:")
print(merged.groupby('classification')['closedPnL'].mean())

print("\nAverage Trade Size (USD) by Sentiment:")
print(merged.groupby('classification')['Size USD'].mean())

print("\nTrade Count by Sentiment:")
print(merged.groupby('classification').size())

# ----------------------------------
# WIN RATE
# ----------------------------------

merged['win'] = merged['closedPnL'] > 0

print("\nWin Rate by Sentiment:")
print(merged.groupby('classification')['win'].mean())

# ----------------------------------
# AVERAGE LEVERAGE PROXY
# ----------------------------------
# (Since leverage column not available,
# we use Size USD as proxy for aggressiveness)

print("\nAverage Position Size (USD) by Sentiment:")
print(merged.groupby('classification')['Size USD'].mean())

# ----------------------------------
# PLOT PnL DISTRIBUTION
# ----------------------------------

plt.figure(figsize=(8,5))
sns.boxplot(data=merged, x='classification', y='closedPnL')
plt.title("PnL Distribution: Fear vs Greed")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("pnl_distribution.png")

print("\nAnalysis completed successfully.")

print("\nAverage Trades per Day by Sentiment:")
daily_trades = merged.groupby(['date','classification']).size().reset_index(name='trade_count')
print(daily_trades.groupby('classification')['trade_count'].mean())

print("\nLong/Short Ratio by Sentiment:")
print(pd.crosstab(merged['classification'], merged['Side'], normalize='index'))

daily_pnl = merged.groupby(['Account','date'])['closedPnL'].sum().reset_index()

print("\nAverage Daily PnL by Sentiment:")
merged_daily = daily_pnl.merge(sentiment[['date','classification']], on='date', how='left')
print(merged_daily.groupby('classification')['closedPnL'].mean())

# Trade Frequency Plot
plt.figure(figsize=(8,5))
daily_trades.groupby('classification')['trade_count'].mean().plot(kind='bar')
plt.title("Average Trades per Day by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Average Trades per Day")
plt.tight_layout()
plt.savefig("trade_frequency.png")
plt.close()

# Win Rate Plot
plt.figure(figsize=(8,5))
merged.groupby('classification')['win'].mean().plot(kind='bar')
plt.title("Win Rate by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Win Rate")
plt.tight_layout()
plt.savefig("win_rate.png")
plt.close()