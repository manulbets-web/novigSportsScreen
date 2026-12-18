# Novig screen: who makes money, by league and market

A trade has a taker (who took a posted price) and a maker (who posted it). A contract pays $1 if its outcome wins, so a side's profit is contracts x result - cost. Returns are profit / stake, before fees. Intervals are 90% and resample games.
Voided markets (paid at a fair value) and unsettled ones are left out.

## 1. Every league, before the start

Takers' return on trades made before the event's start time. Leagues other than the targets are a fixed 1-in-20 sample of markets; their stake is scaled up by 20 here.

| league | games | trades | stake | takers' return (90% interval) | fee before start |
|---|---|---|---|---|---|
| NCAAB | 633 | 822,285 | $44.42M | **-1.1%** (-3.4 to +1.2) | WHEN_LIVE, 0.03 |
| ATP | 3,800 | 333,429 | $29.59M | **-1.6%** (-3.1 to -0.0) | WHEN_LIVE, 0.03 |
| WTA | 2,135 | 169,006 | $14.85M | **-1.6%** (-3.3 to +0.1) | WHEN_LIVE, 0.03 |
| NCAAWB | 3 | 161 | $0.01M | **-18.4%** (too few games) | WHEN_LIVE, 0.03 |

In play (at or after the start time), takers:

| league | games | trades | stake | takers' return (90% interval) |
|---|---|---|---|---|
| NCAAB | 629 | 212,686 | $32.57M | **+1.0%** (-0.3 to +2.2) |
| ATP | 3,872 | 943,843 | $119.18M | **-1.9%** (-2.6 to -1.3) |
| WTA | 2,164 | 422,859 | $53.34M | **-1.2%** (-2.1 to -0.3) |
| NCAAWB | 3 | 764 | $0.07M | **-24.8%** (too few games) |

## NCAAB: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 555 | 178,964 | $18.41M | **-0.5%** (-3.5 to +2.7) |
| SPREAD | 392 | 382,059 | $17.07M | **-0.1%** (-4.0 to +3.8) |
| TOTAL | 282 | 260,892 | $8.88M | **-4.4%** (-9.3 to +0.5) |
| TOTAL_1H | 2 | 200 | $0.03M | **-6.3%** (too few games) |
| MONEY_1H | 1 | 97 | $0.02M | **-68.2%** (too few games) |
| SPREAD_1H | 1 | 73 | $0.01M | **+9.9%** (too few games) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 190 | 2,505 | $0.16M | **+11.2%** (-6.3 to +27.9) |
| 6-24 h | 628 | 226,970 | $9.97M | **-4.8%** (-9.1 to -0.2) |
| 1-6 h | 632 | 435,981 | $16.91M | **-1.7%** (-5.1 to +1.8) |
| 15-60 min | 631 | 108,139 | $9.58M | **-1.7%** (-5.9 to +2.9) |
| last 15 min | 623 | 48,690 | $7.80M | **+5.3%** (+0.6 to +9.9) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 633 | 675,596 | $1.54M | **-0.2%** (-3.2 to +2.7) |
| $25-250 | 632 | 112,376 | $9.94M | **-0.3%** (-2.8 to +2.0) |
| $250 and over | 632 | 34,313 | $32.94M | **-1.4%** (-4.4 to +1.5) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 162 | 7,354 | $0.21M | **+6.0%** (-58.7 to +88.2) |
| 20-40c | 274 | 29,374 | $2.43M | **+19.0%** (-4.5 to +42.4) |
| 40-60c | 537 | 732,186 | $34.16M | **-0.7%** (-3.3 to +1.8) |
| 60-80c | 289 | 47,621 | $4.73M | **-15.0%** (-26.0 to -3.7) |
| over 80c | 167 | 5,750 | $2.89M | **-0.8%** (-6.2 to +4.1) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 609 | 297,254 | $16.52M | **+3.1%** (-7.4 to +14.0) |
| HOME | 609 | 263,939 | $18.99M | **-3.2%** (-11.3 to +4.9) |
| OVER | 282 | 151,193 | $4.23M | **+2.7%** (-10.2 to +15.5) |
| UNDER | 283 | 109,899 | $4.69M | **-10.8%** (-22.9 to +1.9) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 392 | 275,137 | $12.82M | **+1.2%** (-2.7 to +5.3) |
| within 2 points | 154 | 105,770 | $4.11M | **-2.7%** (-9.6 to +4.0) |
| 2.5 to 5 points | 13 | 1,109 | $0.14M | **-36.0%** (too few games) |
| over 5 points | 5 | 43 | $0.00M | **+145.3%** (too few games) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 282 | 181,115 | $6.41M | **-4.5%** (-9.7 to +0.3) |
| within 2 points | 98 | 71,484 | $2.20M | **-3.3%** (-12.2 to +5.4) |
| 2.5 to 5 points | 13 | 7,984 | $0.25M | **-9.9%** (too few games) |
| over 5 points | 6 | 309 | $0.02M | **-19.1%** (too few games) |

| TOTAL_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 2 | 200 | $0.03M | **-6.3%** (too few games) |

| SPREAD_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1 | 73 | $0.01M | **+9.9%** (too few games) |

Return by market and time before start (stake in brackets):

| market | over a day | 6-24 h | 1-6 h | 15-60 min | last 15 min |
|---|---|---|---|---|---|
| MONEY | +18.7% ($0.09M) | +4.2% ($3.88M) | -4.8% ($6.62M) | -2.5% ($4.14M) | +4.2% ($3.68M) |
| SPREAD | +11.6% ($0.05M) | -7.9% ($3.85M) | -0.9% ($6.61M) | -0.8% ($3.63M) | +12.9% ($2.93M) |
| TOTAL | -18.8% ($0.02M) | -14.9% ($2.24M) | +2.5% ($3.67M) | -0.8% ($1.77M) | -10.8% ($1.18M) |
| TOTAL_1H |  |  | -52.3% ($0.00M) | -15.0% ($0.02M) | +38.2% ($0.01M) |
| MONEY_1H |  |  | -40.1% ($0.00M) | -80.5% ($0.02M) | +38.2% ($0.00M) |
| SPREAD_1H |  |  | -62.4% ($0.00M) | -57.8% ($0.00M) | +26.0% ($0.01M) |

Closing prices (the mid between takers' prices on the two outcomes in the last 15 minutes). A slope of 1 means closing prices are right on average; above 1, favourites win more often than priced.

| market | markets | mean spread | slope (se) |
|---|---|---|---|
| MONEY | 431 | 0.7c | 0.72 (0.11) |
| SPREAD | 481 | 1.0c | -0.26 (0.62) |
| TOTAL | 279 | 0.9c | 2.66 (1.07) |

Takers who traded more than 15 minutes before the start paid, on average, 0.4% more than the closing mid (stake-weighted, markets with a close).

### NCAAB: makers before the start

| makers, by market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 555 | 223,088 | $18.06M | **+0.5%** (-2.8 to +3.4) |
| SPREAD | 392 | 425,767 | $16.82M | **+0.1%** (-3.9 to +4.1) |
| TOTAL | 282 | 278,090 | $8.89M | **+4.4%** (-0.4 to +9.8) |
| TOTAL_1H | 2 | 231 | $0.03M | **+6.3%** (too few games) |
| MONEY_1H | 1 | 128 | $0.02M | **+78.1%** (too few games) |
| SPREAD_1H | 1 | 77 | $0.01M | **-10.3%** (too few games) |

## NCAAWB: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 3 | 161 | $0.01M | **-18.4%** (too few games) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 1 | 5 | $0.00M | **+80.0%** (too few games) |
| 6-24 h | 2 | 23 | $0.00M | **-84.0%** (too few games) |
| 1-6 h | 3 | 99 | $0.00M | **-0.5%** (too few games) |
| 15-60 min | 3 | 12 | $0.00M | **-74.2%** (too few games) |
| last 15 min | 3 | 22 | $0.00M | **-3.7%** (too few games) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 3 | 118 | $0.00M | **+13.2%** (too few games) |
| $25-250 | 2 | 40 | $0.00M | **+2.7%** (too few games) |
| $250 and over | 1 | 3 | $0.00M | **-100.0%** (too few games) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 1 | 9 | $0.00M | **-100.0%** (too few games) |
| 20-40c | 2 | 6 | $0.00M | **+174.5%** (too few games) |
| 40-60c | 1 | 124 | $0.01M | **-18.4%** (too few games) |
| 60-80c | 2 | 22 | $0.00M | **-100.0%** (too few games) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 2 | 76 | $0.00M | **+126.8%** (too few games) |
| HOME | 3 | 85 | $0.00M | **-100.0%** (too few games) |

Return by market and time before start (stake in brackets):

| market | over a day | 6-24 h | 1-6 h | 15-60 min | last 15 min |
|---|---|---|---|---|---|
| MONEY | +80.0% ($0.00M) | -84.0% ($0.00M) | -0.5% ($0.00M) | -74.2% ($0.00M) | -3.7% ($0.00M) |

### NCAAWB: makers before the start

| makers, by market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 3 | 263 | $0.01M | **+18.5%** (too few games) |

## Coverage

| league | stake on looked-up markets | settled win/loss | voided |
|---|---|---|---|
| ATP | $306.99M | 99.3% | 0.7% |
| NCAAB | $155.12M | 99.9% | 0.1% |
| WTA | $139.07M | 99.1% | 0.9% |
| NCAAWB | $0.15M | 100.0% | 0.0% |
