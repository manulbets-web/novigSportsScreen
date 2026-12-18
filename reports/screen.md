# Novig screen: who makes money, by league and market

A trade has a taker (who took a posted price) and a maker (who posted it). A contract pays $1 if its outcome wins, so a side's profit is contracts x result - cost. Returns are profit / stake, before fees. Intervals are 90% and resample games.
Voided markets (paid at a fair value) and unsettled ones are left out.

**Lookups are unfinished.** Markets are looked up largest total stake first, and that total includes in-play trading, so a small market already looked up is one whose game finished near its line. To avoid that bias, each unfinished league is limited here to markets whose pre-start stake alone guaranteed a lookup: NCAAB at least $6,766, WTA at least $499, ATP at least $255, NCAAWB at least $1. Smaller markets, which is most alternate lines, are not in yet.

## 1. Every league, before the start

Takers' return on trades made before the event's start time. Leagues other than the targets are a fixed 1-in-20 sample of markets; their stake is scaled up by 20 here.

| league | games | trades | stake | takers' return (90% interval) | fee before start |
|---|---|---|---|---|---|
| NCAAB | 1,671 | 2,328,727 | $100.72M | **-1.2%** (-2.7 to +0.3) | WHEN_LIVE, 0.03 |
| ATP | 2,683 | 298,992 | $28.96M | **-1.6%** (-3.2 to -0.1) | WHEN_LIVE, 0.03 |
| WTA | 1,651 | 137,652 | $13.87M | **-1.5%** (-3.3 to +0.4) | WHEN_LIVE, 0.03 |
| NCAAWB | 872 | 14,582 | $0.49M | **-1.7%** (-7.2 to +3.8) | WHEN_LIVE, 0.03 |

In play (at or after the start time), takers:

| league | games | trades | stake | takers' return (90% interval) |
|---|---|---|---|---|
| NCAAB | 1,624 | 374,381 | $54.99M | **+0.1%** (-0.7 to +1.0) |
| ATP | 2,585 | 707,400 | $93.05M | **-1.9%** (-2.6 to -1.1) |
| WTA | 1,530 | 316,999 | $40.84M | **-1.3%** (-2.4 to -0.2) |
| NCAAWB | 761 | 45,153 | $2.88M | **-4.0%** (-6.3 to -1.7) |

## NCAAB: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| SPREAD | 1,309 | 1,054,607 | $40.31M | **-1.3%** (-3.7 to +0.9) |
| MONEY | 1,058 | 317,317 | $31.71M | **-0.8%** (-2.8 to +1.5) |
| TOTAL | 1,142 | 955,352 | $28.49M | **-1.3%** (-4.1 to +1.6) |
| TOTAL_1H | 11 | 730 | $0.11M | **+5.7%** (too few games) |
| SPREAD_1H | 7 | 528 | $0.06M | **-9.1%** (too few games) |
| MONEY_1H | 3 | 193 | $0.04M | **-62.2%** (too few games) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 576 | 10,278 | $0.56M | **+9.7%** (+2.2 to +16.4) |
| 6-24 h | 1,648 | 803,058 | $26.29M | **-2.5%** (-4.8 to -0.0) |
| 1-6 h | 1,668 | 1,063,689 | $38.24M | **-0.5%** (-2.6 to +1.8) |
| 15-60 min | 1,651 | 300,065 | $19.98M | **-1.9%** (-4.4 to +0.7) |
| last 15 min | 1,634 | 151,637 | $15.65M | **-0.1%** (-3.2 to +3.0) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 1,671 | 1,960,660 | $4.08M | **-1.5%** (-3.7 to +0.7) |
| $25-250 | 1,671 | 287,428 | $24.95M | **-0.2%** (-1.6 to +1.2) |
| $250 and over | 1,671 | 80,639 | $71.68M | **-1.5%** (-3.3 to +0.3) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 307 | 15,468 | $0.39M | **-5.1%** (-49.9 to +47.3) |
| 20-40c | 525 | 59,894 | $3.83M | **+13.7%** (-3.2 to +31.4) |
| 40-60c | 1,616 | 2,168,867 | $83.05M | **-1.2%** (-2.8 to +0.4) |
| 60-80c | 576 | 71,842 | $7.61M | **-9.6%** (-17.4 to -1.3) |
| over 80c | 322 | 12,656 | $5.84M | **+0.5%** (-3.0 to +3.7) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 1,499 | 624,267 | $33.60M | **+3.4%** (-3.3 to +10.0) |
| HOME | 1,499 | 748,378 | $38.51M | **-5.0%** (-10.4 to +0.3) |
| OVER | 1,143 | 519,545 | $13.75M | **-0.0%** (-6.6 to +6.3) |
| UNDER | 1,143 | 436,537 | $14.85M | **-2.4%** (-9.3 to +4.7) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,309 | 640,206 | $27.68M | **+0.1%** (-2.3 to +2.8) |
| within 2 points | 636 | 398,993 | $11.85M | **-3.7%** (-7.1 to -0.1) |
| 2.5 to 5 points | 57 | 11,741 | $0.68M | **-20.6%** (-33.7 to -8.0) |
| over 5 points | 10 | 3,667 | $0.10M | **+4.3%** (too few games) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,142 | 614,844 | $17.59M | **-1.3%** (-4.3 to +1.6) |
| within 2 points | 586 | 300,335 | $9.79M | **-2.2%** (-6.2 to +1.7) |
| 2.5 to 5 points | 89 | 38,813 | $1.04M | **+9.2%** (-1.8 to +20.2) |
| over 5 points | 8 | 1,360 | $0.08M | **-16.0%** (too few games) |

| TOTAL_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 11 | 730 | $0.11M | **+5.7%** (too few games) |

| SPREAD_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 7 | 528 | $0.06M | **-9.1%** (too few games) |

Return by market and time before start (stake in brackets):

| market | over a day | 6-24 h | 1-6 h | 15-60 min | last 15 min |
|---|---|---|---|---|---|
| SPREAD | +14.4% ($0.19M) | -3.3% ($10.85M) | -1.1% ($15.69M) | -3.3% ($7.48M) | +3.6% ($6.10M) |
| MONEY | +11.1% ($0.31M) | +1.7% ($7.63M) | -2.9% ($11.31M) | -1.9% ($6.59M) | +0.7% ($5.88M) |
| TOTAL | -10.9% ($0.06M) | -5.3% ($7.82M) | +2.9% ($11.19M) | -0.1% ($5.84M) | -7.5% ($3.59M) |
| TOTAL_1H |  | +68.0% ($0.00M) | -9.9% ($0.04M) | +6.2% ($0.04M) | +22.9% ($0.04M) |
| SPREAD_1H |  | +81.1% ($0.00M) | +13.9% ($0.01M) | +3.5% ($0.01M) | -24.5% ($0.03M) |
| MONEY_1H |  |  | -61.5% ($0.00M) | -74.0% ($0.02M) | -49.8% ($0.02M) |

Closing prices (the mid between takers' prices on the two outcomes in the last 15 minutes). A slope of 1 means closing prices are right on average; above 1, favourites win more often than priced.

| market | markets | mean spread | slope (se) |
|---|---|---|---|
| SPREAD | 1,562 | 0.9c | 0.12 (0.36) |
| MONEY | 814 | 0.6c | 0.89 (0.09) |
| TOTAL | 1,214 | 0.8c | 1.27 (0.46) |

Takers who traded more than 15 minutes before the start paid, on average, 0.4% more than the closing mid (stake-weighted, markets with a close).

### NCAAB: makers before the start

| makers, by market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| SPREAD | 1,309 | 1,176,878 | $39.69M | **+1.3%** (-1.0 to +3.5) |
| MONEY | 1,058 | 403,170 | $30.66M | **+0.8%** (-1.3 to +3.0) |
| TOTAL | 1,142 | 1,020,343 | $28.45M | **+1.3%** (-1.6 to +4.1) |
| TOTAL_1H | 11 | 984 | $0.12M | **-5.6%** (too few games) |
| SPREAD_1H | 7 | 697 | $0.05M | **+9.5%** (too few games) |
| MONEY_1H | 3 | 286 | $0.04M | **+66.7%** (too few games) |

## NCAAWB: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 686 | 7,735 | $0.27M | **-5.1%** (-10.2 to +0.1) |
| SPREAD | 525 | 4,412 | $0.14M | **-1.2%** (-14.1 to +11.1) |
| TOTAL | 379 | 2,394 | $0.08M | **+8.9%** (-3.0 to +20.5) |
| SPREAD_1H | 3 | 36 | $0.00M | **+38.3%** (too few games) |
| TOTAL_1H | 2 | 5 | $0.00M | **+64.4%** (too few games) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 103 | 497 | $0.00M | **+4.3%** (-25.9 to +29.8) |
| 6-24 h | 461 | 3,012 | $0.08M | **-13.7%** (-28.5 to +3.1) |
| 1-6 h | 703 | 5,755 | $0.18M | **+2.0%** (-5.1 to +8.6) |
| 15-60 min | 525 | 2,918 | $0.13M | **+3.2%** (-5.4 to +12.1) |
| last 15 min | 446 | 2,400 | $0.10M | **-4.6%** (-14.7 to +5.4) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 831 | 10,588 | $0.08M | **-9.2%** (-14.8 to -3.7) |
| $25-250 | 587 | 3,740 | $0.29M | **-3.1%** (-9.1 to +2.6) |
| $250 and over | 132 | 254 | $0.13M | **+5.8%** (-5.9 to +16.7) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 272 | 1,516 | $0.01M | **-54.6%** (-73.9 to -32.1) |
| 20-40c | 281 | 1,744 | $0.05M | **-35.2%** (-58.8 to -4.8) |
| 40-60c | 642 | 7,357 | $0.26M | **-0.4%** (-9.9 to +8.6) |
| 60-80c | 421 | 2,555 | $0.10M | **+9.1%** (-2.0 to +18.2) |
| over 80c | 254 | 1,410 | $0.08M | **+6.0%** (+2.5 to +8.9) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 707 | 5,995 | $0.20M | **-7.0%** (-18.9 to +3.8) |
| HOME | 680 | 6,188 | $0.22M | **-0.8%** (-13.5 to +11.9) |
| OVER | 291 | 1,068 | $0.03M | **+12.8%** (-11.3 to +33.6) |
| UNDER | 250 | 1,331 | $0.04M | **+6.0%** (-14.3 to +26.7) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 525 | 2,774 | $0.11M | **-2.9%** (-18.1 to +13.1) |
| within 2 points | 152 | 763 | $0.02M | **+20.6%** (+4.8 to +32.4) |
| 2.5 to 5 points | 143 | 592 | $0.01M | **-26.3%** (-48.1 to -2.3) |
| over 5 points | 71 | 283 | $0.00M | **-8.5%** (-24.6 to +8.9) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 379 | 1,865 | $0.07M | **+11.7%** (-1.6 to +23.6) |
| within 2 points | 68 | 223 | $0.00M | **+17.8%** (-12.7 to +40.9) |
| 2.5 to 5 points | 78 | 244 | $0.00M | **-32.1%** (-47.0 to -13.3) |
| over 5 points | 36 | 62 | $0.00M | **-35.1%** (-70.2 to -6.1) |

| SPREAD_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 3 | 10 | $0.00M | **+35.3%** (too few games) |
| within 2 points | 2 | 8 | $0.00M | **-54.9%** (too few games) |
| 2.5 to 5 points | 1 | 3 | $0.00M | **-100.0%** (too few games) |
| over 5 points | 2 | 15 | $0.00M | **+78.4%** (too few games) |

| TOTAL_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 2 | 5 | $0.00M | **+64.4%** (too few games) |

Return by market and time before start (stake in brackets):

| market | over a day | 6-24 h | 1-6 h | 15-60 min | last 15 min |
|---|---|---|---|---|---|
| MONEY | +4.3% ($0.00M) | -9.2% ($0.05M) | +2.3% ($0.10M) | -3.9% ($0.07M) | -16.5% ($0.05M) |
| SPREAD |  | -24.3% ($0.03M) | +5.7% ($0.06M) | -3.8% ($0.03M) | +14.4% ($0.02M) |
| TOTAL |  | -0.9% ($0.01M) | -8.4% ($0.02M) | +30.5% ($0.03M) | +5.9% ($0.02M) |
| SPREAD_1H |  | -100.0% ($0.00M) | +61.0% ($0.00M) | +51.4% ($0.00M) |  |
| TOTAL_1H |  | -100.0% ($0.00M) | +119.4% ($0.00M) |  |  |

Closing prices (the mid between takers' prices on the two outcomes in the last 15 minutes). A slope of 1 means closing prices are right on average; above 1, favourites win more often than priced.

| market | markets | mean spread | slope (se) |
|---|---|---|---|

Takers who traded more than 15 minutes before the start paid, on average, 2.3% more than the closing mid (stake-weighted, markets with a close).

### NCAAWB: makers before the start

| makers, by market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 686 | 11,778 | $0.31M | **+4.4%** (+0.1 to +8.8) |
| SPREAD | 525 | 5,741 | $0.14M | **+1.2%** (-12.0 to +14.6) |
| TOTAL | 379 | 3,181 | $0.08M | **-9.4%** (-21.3 to +3.5) |
| SPREAD_1H | 3 | 38 | $0.00M | **-32.6%** (too few games) |
| TOTAL_1H | 2 | 6 | $0.00M | **-52.7%** (too few games) |

## Coverage

| league | stake on looked-up markets | settled win/loss | voided |
|---|---|---|---|
| NCAAB | $412.25M | 99.9% | 0.1% |
| ATP | $309.14M | 99.3% | 0.7% |
| WTA | $139.48M | 99.1% | 0.9% |
| NCAAWB | $9.15M | 100.0% | 0.0% |
