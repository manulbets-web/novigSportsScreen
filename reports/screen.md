# Novig screen: who makes money, by league and market

A trade has a taker (who took a posted price) and a maker (who posted it). A contract pays $1 if its outcome wins, so a side's profit is contracts x result - cost. Returns are profit / stake, before fees. Intervals are 90% and resample games.
Voided markets (paid at a fair value) and unsettled ones are left out.

**Lookups are unfinished.** Markets are looked up largest total stake first, and that total includes in-play trading, so a small market already looked up is one whose game finished near its line. To avoid that bias, each unfinished league is limited here to markets whose pre-start stake alone guaranteed a lookup: MLB at least $67,384, Champions League at least $42,929, NCAAF at least $13,852, NFL at least $10,105, Bundesliga at least $7,800, NBA at least $3,220, NHL at least $2,297, WNBA at least $1,590, MLS at least $1,263, UEFA Nations League at least $1,161, Ligue 1 at least $1,139, Serie A at least $1,114, EPL at least $1,048, La Liga at least $1,031, PGA at least $1,000, UFC at least $992, Liga MX at least $976, Europa League at least $843, KBO at least $776, WTA at least $499, Boxing at least $480, ATP at least $255. Smaller markets, which is most alternate lines, are not in yet.

## 1. Every league, before the start

Takers' return on trades made before the event's start time. Leagues other than the targets are a fixed 1-in-20 sample of markets; their stake is scaled up by 20 here.

| league | games | trades | stake | takers' return (90% interval) | fee before start |
|---|---|---|---|---|---|
| NCAAB | 1,954 | 4,417,092 | $141.54M | **-1.3%** (-2.4 to -0.1) | WHEN_LIVE, 0.03 |
| ATP | 2,683 | 298,992 | $28.96M | **-1.6%** (-3.2 to -0.1) | WHEN_LIVE, 0.03 |
| NFL | 137 | 119,449 | $407.56M | **-3.0%** (-8.6 to +3.3) | WHEN_LIVE, 0.03 |
| WTA | 1,651 | 137,652 | $13.87M | **-1.5%** (-3.3 to +0.2) | WHEN_LIVE, 0.03 |
| NBA | 281 | 156,460 | $195.66M | **+0.9%** (-3.0 to +4.7) | WHEN_LIVE, 0.03 |
| NCAAF | 134 | 65,728 | $191.90M | **+0.9%** (-5.3 to +7.5) | WHEN_LIVE, 0.03 |
| MLB | 25 | 18,856 | $66.38M | **+3.1%** (-7.1 to +12.9) | WHEN_LIVE, 0.03 |
| NHL | 143 | 35,057 | $56.28M | **-4.8%** (-11.4 to +1.8) | WHEN_LIVE, 0.03 |
| WNBA | 63 | 12,365 | $23.95M | **+5.2%** (-3.9 to +13.2) | WHEN_LIVE, 0.03 |
| UFC | 16 | 6,076 | $16.11M | **-5.5%** (too few games) | WHEN_LIVE, 0.03 |
| NCAAWB | 956 | 14,979 | $0.50M | **-1.9%** (-7.6 to +3.6) | WHEN_LIVE, 0.03 |
| EPL | 16 | 3,398 | $5.88M | **+18.1%** (too few games) | WHEN_LIVE, 0.03 |
| La Liga | 17 | 931 | $3.42M | **-29.6%** (too few games) | WHEN_LIVE, 0.03 |
| MLS | 23 | 1,226 | $3.37M | **+6.9%** (-14.9 to +26.8) | WHEN_LIVE, 0.03 |
| Serie A | 15 | 711 | $2.13M | **+12.4%** (too few games) | WHEN_LIVE, 0.03 |
| PGA | 8 | 531 | $1.91M | **-9.3%** (too few games) | WHEN_LIVE, 0.03 |
| Europa League | 14 | 505 | $1.39M | **-13.0%** (too few games) | WHEN_LIVE, 0.03 |
| Champions League | 1 | 1,285 | $0.90M | **+37.8%** (too few games) | WHEN_LIVE, 0.03 |
| Ligue 1 | 6 | 312 | $0.26M | **-35.6%** (too few games) | WHEN_LIVE, 0.03 |
| Bundesliga | 1 | 54 | $0.25M | **-81.2%** (too few games) | WHEN_LIVE, 0.03 |
| Liga MX | 4 | 117 | $0.21M | **+26.7%** (too few games) | WHEN_LIVE, 0.03 |
| UEFA Nations League | 2 | 87 | $0.16M | **+31.3%** (too few games) | WHEN_LIVE, 0.03 |
| KBO | 3 | 183 | $0.14M | **-9.1%** (too few games) | WHEN_LIVE, 0.03 |
| Boxing | 1 | 8 | $0.04M | **+5.0%** (too few games) | WHEN_LIVE, 0.03 |

In play (at or after the start time), takers:

| league | games | trades | stake | takers' return (90% interval) |
|---|---|---|---|---|
| NCAAB | 1,953 | 855,463 | $93.97M | **+0.2%** (-0.5 to +0.9) |
| ATP | 2,585 | 707,400 | $93.05M | **-1.9%** (-2.7 to -1.1) |
| NFL | 130 | 51,176 | $169.03M | **+0.3%** (-3.7 to +4.7) |
| WTA | 1,530 | 316,999 | $40.84M | **-1.3%** (-2.3 to -0.2) |
| NBA | 242 | 22,972 | $71.37M | **-2.7%** (-6.7 to +0.8) |
| NCAAF | 132 | 23,355 | $93.89M | **+1.9%** (-6.6 to +11.5) |
| MLB | 24 | 10,489 | $39.98M | **-1.1%** (-5.1 to +2.3) |
| NHL | 97 | 10,240 | $23.17M | **-1.8%** (-8.8 to +6.2) |
| WNBA | 41 | 4,876 | $10.94M | **-2.3%** (-14.1 to +7.9) |
| UFC | 14 | 1,408 | $1.75M | **-10.7%** (too few games) |
| NCAAWB | 1,136 | 74,338 | $3.86M | **-4.6%** (-6.4 to -2.6) |
| EPL | 15 | 1,219 | $2.00M | **-9.1%** (too few games) |
| La Liga | 15 | 428 | $1.84M | **-6.4%** (too few games) |
| MLS | 18 | 364 | $0.80M | **-0.2%** (too few games) |
| Serie A | 13 | 418 | $1.34M | **+6.0%** (too few games) |
| PGA | 3 | 429 | $0.93M | **-8.4%** (too few games) |
| Europa League | 12 | 349 | $0.87M | **-1.3%** (too few games) |
| Champions League | 1 | 207 | $0.21M | **+43.6%** (too few games) |
| Ligue 1 | 6 | 212 | $0.75M | **+3.7%** (too few games) |
| Liga MX | 4 | 158 | $0.86M | **-13.1%** (too few games) |
| UEFA Nations League | 2 | 102 | $0.12M | **+30.2%** (too few games) |
| KBO | 3 | 49 | $0.08M | **+0.2%** (too few games) |

## NCAAB: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| SPREAD | 1,953 | 1,865,979 | $56.30M | **-1.2%** (-3.1 to +0.6) |
| TOTAL | 1,952 | 2,140,704 | $47.73M | **-1.3%** (-3.2 to +0.7) |
| MONEY | 1,831 | 362,077 | $33.89M | **-0.9%** (-3.0 to +1.0) |
| TOTAL_1H | 1,539 | 23,550 | $1.98M | **-1.7%** (-5.2 to +1.6) |
| SPREAD_1H | 1,241 | 10,955 | $0.91M | **-9.6%** (-13.9 to -5.0) |
| MONEY_1H | 738 | 3,744 | $0.39M | **-11.7%** (-18.5 to -4.2) |
| TEAM_TOTAL | 1,219 | 9,843 | $0.33M | **-5.7%** (-12.3 to +1.2) |
| TEAM_TOTAL_1H | 90 | 240 | $0.01M | **-12.8%** (-31.2 to +8.7) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 854 | 16,523 | $0.88M | **+5.9%** (+0.3 to +11.1) |
| 6-24 h | 1,946 | 1,506,872 | $39.23M | **-2.4%** (-4.3 to -0.6) |
| 1-6 h | 1,953 | 1,947,392 | $51.81M | **-0.6%** (-2.4 to +1.2) |
| 15-60 min | 1,953 | 632,258 | $27.81M | **-1.4%** (-3.5 to +0.7) |
| last 15 min | 1,952 | 314,047 | $21.81M | **-0.8%** (-3.4 to +1.7) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 1,954 | 3,806,552 | $7.21M | **-1.9%** (-3.5 to -0.4) |
| $25-250 | 1,954 | 493,784 | $42.46M | **-0.7%** (-1.7 to +0.3) |
| $250 and over | 1,953 | 116,756 | $91.87M | **-1.5%** (-3.0 to +0.1) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 1,350 | 43,726 | $0.62M | **-11.5%** (-42.8 to +23.4) |
| 20-40c | 1,834 | 321,532 | $5.39M | **+10.6%** (-1.0 to +22.5) |
| 40-60c | 1,954 | 3,873,244 | $117.00M | **-1.3%** (-2.5 to -0.0) |
| 60-80c | 1,881 | 145,211 | $10.82M | **-7.3%** (-13.1 to -1.5) |
| over 80c | 1,369 | 33,379 | $7.70M | **+0.6%** (-2.2 to +3.0) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 1,954 | 966,228 | $43.18M | **+2.7%** (-2.7 to +8.1) |
| HOME | 1,954 | 1,276,527 | $48.31M | **-4.7%** (-9.3 to +0.1) |
| OVER | 1,952 | 1,229,244 | $24.77M | **+0.4%** (-4.6 to +5.2) |
| UNDER | 1,952 | 945,093 | $25.28M | **-3.0%** (-8.0 to +2.0) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,953 | 741,421 | $30.27M | **-0.1%** (-2.4 to +2.2) |
| within 2 points | 1,930 | 911,972 | $20.88M | **-2.6%** (-5.0 to -0.4) |
| 2.5 to 5 points | 1,809 | 144,970 | $3.44M | **-3.5%** (-7.6 to +0.4) |
| over 5 points | 1,569 | 67,616 | $1.71M | **+1.7%** (-2.2 to +5.3) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,952 | 732,289 | $20.68M | **-1.3%** (-3.9 to +1.3) |
| within 2 points | 1,940 | 932,635 | $20.90M | **-1.9%** (-4.0 to +0.5) |
| 2.5 to 5 points | 1,806 | 361,418 | $5.00M | **+1.5%** (-2.1 to +5.0) |
| over 5 points | 1,478 | 114,362 | $1.15M | **-2.6%** (-9.6 to +4.1) |

| TOTAL_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,539 | 16,168 | $1.57M | **-2.1%** (-5.9 to +1.9) |
| within 2 points | 893 | 6,808 | $0.40M | **-0.5%** (-5.7 to +4.9) |
| 2.5 to 5 points | 42 | 208 | $0.01M | **-2.1%** (-31.8 to +27.9) |
| over 5 points | 24 | 366 | $0.00M | **+50.4%** (-10.3 to +124.7) |

| SPREAD_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,241 | 7,990 | $0.78M | **-10.9%** (-16.2 to -5.8) |
| within 2 points | 491 | 2,596 | $0.12M | **-2.1%** (-10.0 to +5.1) |
| 2.5 to 5 points | 108 | 354 | $0.01M | **+6.4%** (-16.2 to +29.8) |
| over 5 points | 7 | 15 | $0.00M | **-66.1%** (too few games) |

Return by market and time before start (stake in brackets):

| market | over a day | 6-24 h | 1-6 h | 15-60 min | last 15 min |
|---|---|---|---|---|---|
| SPREAD | +10.8% ($0.35M) | -2.7% ($16.35M) | -0.9% ($21.62M) | -2.5% ($9.93M) | +2.4% ($8.06M) |
| TOTAL | -10.3% ($0.20M) | -4.5% ($14.18M) | +1.8% ($17.15M) | +0.5% ($9.93M) | -5.0% ($6.27M) |
| MONEY | +10.3% ($0.34M) | +1.7% ($8.45M) | -3.3% ($12.06M) | -2.2% ($6.92M) | +1.0% ($6.12M) |
| TOTAL_1H |  | -3.9% ($0.16M) | -0.5% ($0.58M) | +0.8% ($0.55M) | -4.4% ($0.68M) |
| SPREAD_1H |  | -16.0% ($0.03M) | -7.7% ($0.18M) | -6.7% ($0.27M) | -11.6% ($0.44M) |
| MONEY_1H | -100.0% ($0.00M) | -8.3% ($0.01M) | -10.8% ($0.07M) | -11.8% ($0.13M) | -12.2% ($0.17M) |
| TEAM_TOTAL | -98.3% ($0.00M) | +4.2% ($0.04M) | -9.1% ($0.14M) | -4.8% ($0.08M) | -5.5% ($0.06M) |
| TEAM_TOTAL_1H |  | -42.1% ($0.00M) | +16.9% ($0.00M) | -15.8% ($0.00M) | -17.4% ($0.01M) |

Closing prices (the mid between takers' prices on the two outcomes in the last 15 minutes). A slope of 1 means closing prices are right on average; above 1, favourites win more often than priced.

| market | markets | mean spread | slope (se) |
|---|---|---|---|
| SPREAD | 3,409 | 0.9c | 0.84 (0.14) |
| TOTAL | 3,359 | 0.8c | 1.09 (0.20) |
| MONEY | 1,088 | 0.6c | 0.94 (0.07) |
| TOTAL_1H | 595 | 3.5c | -0.08 (0.55) |
| SPREAD_1H | 363 | 4.1c | 0.33 (0.73) |

Takers who traded more than 15 minutes before the start paid, on average, 0.4% more than the closing mid (stake-weighted, markets with a close).

### NCAAB: makers before the start

| makers, by market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| SPREAD | 1,953 | 2,058,923 | $55.03M | **+1.2%** (-0.6 to +3.1) |
| TOTAL | 1,952 | 2,276,032 | $47.61M | **+1.3%** (-0.7 to +3.2) |
| MONEY | 1,831 | 461,946 | $35.32M | **+0.9%** (-1.0 to +2.8) |
| TOTAL_1H | 1,539 | 31,767 | $1.93M | **+1.8%** (-1.7 to +5.4) |
| SPREAD_1H | 1,241 | 16,290 | $0.84M | **+10.4%** (+5.6 to +15.5) |
| MONEY_1H | 738 | 5,059 | $0.37M | **+12.4%** (+4.9 to +20.0) |
| TEAM_TOTAL | 1,219 | 12,772 | $0.30M | **+6.3%** (-1.2 to +13.6) |
| TEAM_TOTAL_1H | 90 | 439 | $0.01M | **+16.9%** (-10.7 to +41.2) |

## NCAAWB: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 771 | 7,949 | $0.27M | **-5.3%** (-10.4 to -0.4) |
| SPREAD | 544 | 4,541 | $0.15M | **-1.5%** (-14.5 to +11.2) |
| TOTAL | 398 | 2,448 | $0.08M | **+8.8%** (-3.1 to +20.6) |
| SPREAD_1H | 3 | 36 | $0.00M | **+38.3%** (too few games) |
| TOTAL_1H | 2 | 5 | $0.00M | **+64.4%** (too few games) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 111 | 549 | $0.00M | **+3.3%** (-28.5 to +28.3) |
| 6-24 h | 514 | 3,160 | $0.09M | **-13.7%** (-28.1 to +3.1) |
| 1-6 h | 736 | 5,838 | $0.18M | **+1.6%** (-4.9 to +8.5) |
| 15-60 min | 543 | 3,004 | $0.13M | **+3.1%** (-5.4 to +11.2) |
| last 15 min | 459 | 2,428 | $0.10M | **-4.8%** (-14.9 to +5.6) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 913 | 10,966 | $0.08M | **-9.3%** (-14.5 to -3.7) |
| $25-250 | 596 | 3,758 | $0.29M | **-3.3%** (-9.3 to +2.5) |
| $250 and over | 133 | 255 | $0.13M | **+5.5%** (-6.0 to +16.3) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 321 | 1,613 | $0.01M | **-54.4%** (-73.1 to -29.9) |
| 20-40c | 312 | 1,810 | $0.05M | **-36.0%** (-59.4 to -8.1) |
| 40-60c | 661 | 7,452 | $0.26M | **-0.4%** (-9.6 to +8.3) |
| 60-80c | 434 | 2,632 | $0.10M | **+8.7%** (-2.4 to +18.8) |
| over 80c | 270 | 1,472 | $0.08M | **+6.0%** (+2.3 to +8.9) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 761 | 6,126 | $0.20M | **-7.5%** (-19.1 to +4.0) |
| HOME | 727 | 6,400 | $0.22M | **-0.8%** (-14.0 to +12.0) |
| OVER | 304 | 1,098 | $0.03M | **+12.9%** (-10.9 to +32.8) |
| UNDER | 261 | 1,355 | $0.04M | **+5.7%** (-14.9 to +26.1) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 544 | 2,840 | $0.11M | **-3.4%** (-18.6 to +13.3) |
| within 2 points | 155 | 770 | $0.02M | **+20.5%** (+6.3 to +32.0) |
| 2.5 to 5 points | 146 | 598 | $0.01M | **-26.3%** (-48.0 to -1.9) |
| over 5 points | 75 | 333 | $0.00M | **-8.5%** (-24.7 to +9.7) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 398 | 1,885 | $0.07M | **+11.5%** (-1.2 to +23.5) |
| within 2 points | 77 | 234 | $0.00M | **+18.3%** (-11.1 to +40.8) |
| 2.5 to 5 points | 84 | 258 | $0.00M | **-32.0%** (-48.5 to -13.7) |
| over 5 points | 39 | 71 | $0.00M | **-35.2%** (-69.1 to -7.5) |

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
| MONEY | +3.3% ($0.00M) | -9.2% ($0.05M) | +2.0% ($0.10M) | -3.9% ($0.07M) | -16.8% ($0.05M) |
| SPREAD |  | -24.3% ($0.03M) | +4.9% ($0.06M) | -3.8% ($0.03M) | +14.4% ($0.02M) |
| TOTAL |  | -0.9% ($0.01M) | -8.4% ($0.02M) | +29.9% ($0.03M) | +6.0% ($0.02M) |
| SPREAD_1H |  | -100.0% ($0.00M) | +61.0% ($0.00M) | +51.4% ($0.00M) |  |
| TOTAL_1H |  | -100.0% ($0.00M) | +119.4% ($0.00M) |  |  |

Closing prices (the mid between takers' prices on the two outcomes in the last 15 minutes). A slope of 1 means closing prices are right on average; above 1, favourites win more often than priced.

| market | markets | mean spread | slope (se) |
|---|---|---|---|

Takers who traded more than 15 minutes before the start paid, on average, 2.3% more than the closing mid (stake-weighted, markets with a close).

### NCAAWB: makers before the start

| makers, by market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 771 | 12,031 | $0.31M | **+4.6%** (+0.3 to +8.8) |
| SPREAD | 544 | 5,873 | $0.14M | **+1.6%** (-11.2 to +14.8) |
| TOTAL | 398 | 3,237 | $0.08M | **-9.2%** (-21.7 to +3.6) |
| SPREAD_1H | 3 | 38 | $0.00M | **-32.6%** (too few games) |
| TOTAL_1H | 2 | 6 | $0.00M | **-52.7%** (too few games) |

## Coverage

| league | stake on looked-up markets | settled win/loss | voided |
|---|---|---|---|
| NCAAB | $470.09M | 99.9% | 0.1% |
| ATP | $309.14M | 99.3% | 0.7% |
| WTA | $139.48M | 99.1% | 0.9% |
| NFL | $69.73M | 99.9% | 0.1% |
| NCAAF | $37.66M | 99.9% | 0.0% |
| NBA | $32.96M | 99.6% | 0.4% |
| MLB | $21.37M | 99.4% | 0.6% |
| NCAAWB | $9.24M | 100.0% | 0.0% |
| NHL | $8.65M | 100.0% | 0.0% |
| WNBA | $3.68M | 99.9% | 0.1% |
| UFC | $1.84M | 100.0% | 0.0% |
| EPL | $1.08M | 100.0% | 0.0% |
| Champions League | $0.68M | 100.0% | 0.0% |
| La Liga | $0.55M | 100.0% | 0.0% |
| MLS | $0.46M | 100.0% | 0.0% |
| PGA | $0.44M | 97.6% | 2.4% |
| Serie A | $0.41M | 100.0% | 0.0% |
| Bundesliga | $0.27M | 100.0% | 0.0% |
| Europa League | $0.23M | 100.0% | 0.0% |
| Liga MX | $0.17M | 100.0% | 0.0% |
| Ligue 1 | $0.15M | 100.0% | 0.0% |
| UEFA Nations League | $0.06M | 100.0% | 0.0% |
| Dota 2 | $0.05M | 100.0% | 0.0% |
| Counter Strike 2 | $0.03M | 100.0% | 0.0% |
| KBO | $0.02M | 100.0% | 0.0% |
| Boxing | $0.00M | 100.0% | 0.0% |
| NPB | $0.00M | 100.0% | 0.0% |
