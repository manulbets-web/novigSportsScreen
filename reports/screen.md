# Novig screen: who makes money, by league and market

A trade has a taker (who took a posted price) and a maker (who posted it). A contract pays $1 if its outcome wins, so a side's profit is contracts x result - cost. Returns are profit / stake, before fees. Intervals are 90% and resample games.
Voided markets (paid at a fair value) and unsettled ones are left out.

## 1. Every league, before the start

Takers' return on trades made before the event's start time. Leagues other than the targets are a fixed 1-in-20 sample of markets; their stake is scaled up by 20 here.

| league | games | trades | stake | takers' return (90% interval) | fee before start |
|---|---|---|---|---|---|
| NCAAB | 1,954 | 4,417,092 | $141.54M | **-1.3%** (-2.4 to -0.1) | WHEN_LIVE, 0.03 |
| ATP | 3,800 | 333,786 | $29.64M | **-1.6%** (-3.2 to -0.1) | WHEN_LIVE, 0.03 |
| NFL | 251 | 213,183 | $499.70M | **-2.5%** (-7.1 to +2.6) | WHEN_LIVE, 0.03 |
| NCAAF | 993 | 138,386 | $310.80M | **-0.2%** (-4.5 to +4.5) | WHEN_LIVE, 0.03 |
| WTA | 2,135 | 169,156 | $14.86M | **-1.6%** (-3.3 to +0.1) | WHEN_LIVE, 0.03 |
| NBA | 440 | 242,368 | $255.10M | **+0.2%** (-2.9 to +3.2) | WHEN_LIVE, 0.03 |
| MLB | 766 | 91,489 | $196.60M | **+0.7%** (-3.7 to +4.8) | WHEN_LIVE, 0.03 |
| NHL | 548 | 82,485 | $100.53M | **-5.1%** (-10.6 to +0.5) | WHEN_LIVE, 0.03 |
| WNBA | 128 | 19,460 | $30.20M | **+2.7%** (-5.2 to +8.9) | WHEN_LIVE, 0.03 |
| UFC | 89 | 9,305 | $22.46M | **-8.7%** (-29.9 to +4.4) | WHEN_LIVE, 0.03 |
| NCAAWB | 956 | 14,979 | $0.50M | **-1.9%** (-7.3 to +3.4) | WHEN_LIVE, 0.03 |
| EPL | 99 | 5,316 | $8.43M | **+4.6%** (-20.1 to +22.4) | WHEN_LIVE, 0.03 |
| Champions League | 81 | 5,432 | $8.24M | **+5.3%** (-7.3 to +18.1) | WHEN_LIVE, 0.03 |
| MLS | 127 | 3,344 | $8.07M | **+16.6%** (+1.3 to +27.8) | WHEN_LIVE, 0.03 |
| La Liga | 81 | 1,965 | $5.99M | **-31.4%** (-56.4 to +15.0) | WHEN_LIVE, 0.03 |
| Serie A | 82 | 1,684 | $4.05M | **+11.5%** (-1.4 to +23.0) | WHEN_LIVE, 0.03 |
| PGA | 88 | 1,057 | $2.64M | **-8.4%** (-19.1 to +1.5) | WHEN_LIVE, 0.03 |
| Bundesliga | 57 | 1,168 | $2.40M | **+5.4%** (-26.0 to +42.0) | WHEN_LIVE, 0.03 |
| Europa League | 51 | 938 | $1.98M | **-14.7%** (-29.1 to +0.3) | WHEN_LIVE, 0.03 |
| UEFA Nations League | 56 | 826 | $0.97M | **-3.3%** (-18.4 to +16.8) | WHEN_LIVE, 0.03 |
| Ligue 1 | 63 | 696 | $0.86M | **-12.0%** (-37.0 to +7.4) | WHEN_LIVE, 0.03 |
| Liga MX | 27 | 436 | $0.58M | **+31.3%** (-13.8 to +64.7) | WHEN_LIVE, 0.03 |
| Counter Strike 2 | 19 | 257 | $0.26M | **-0.0%** (too few games) | WHEN_LIVE, 0.03 |
| KBO | 10 | 235 | $0.16M | **-6.1%** (too few games) | WHEN_LIVE, 0.03 |
| Boxing | 4 | 13 | $0.05M | **+23.7%** (too few games) | WHEN_LIVE, 0.03 |
| NPB | 9 | 41 | $0.05M | **+45.8%** (too few games) | WHEN_LIVE, 0.03 |
| Dota 2 | 10 | 33 | $0.04M | **-6.6%** (too few games) | WHEN_LIVE, 0.03 |
| NASCAR | 4 | 34 | $0.01M | **-48.2%** (too few games) | WHEN_LIVE, 0.03 |
| Valorant | 1 | 14 | $0.00M | **-90.5%** (too few games) | WHEN_LIVE, 0.03 |
| F1 | 2 | 5 | $0.00M | **+26.3%** (too few games) | WHEN_LIVE, 0.03 |

In play (at or after the start time), takers:

| league | games | trades | stake | takers' return (90% interval) |
|---|---|---|---|---|
| NCAAB | 1,953 | 855,463 | $93.97M | **+0.2%** (-0.5 to +0.9) |
| ATP | 3,885 | 951,580 | $120.15M | **-2.0%** (-2.6 to -1.3) |
| NFL | 242 | 76,972 | $215.64M | **+0.1%** (-3.3 to +3.6) |
| NCAAF | 906 | 59,596 | $179.34M | **+0.4%** (-4.3 to +5.6) |
| WTA | 2,169 | 423,919 | $53.51M | **-1.2%** (-2.1 to -0.3) |
| NBA | 454 | 54,587 | $121.50M | **-3.5%** (-7.0 to -0.3) |
| MLB | 522 | 27,868 | $85.58M | **-0.9%** (-3.8 to +2.2) |
| NHL | 464 | 21,113 | $41.37M | **-2.4%** (-6.9 to +2.3) |
| WNBA | 115 | 6,001 | $12.92M | **-2.5%** (-12.5 to +6.6) |
| UFC | 82 | 4,124 | $5.42M | **+5.8%** (-10.7 to +26.9) |
| NCAAWB | 1,136 | 74,338 | $3.86M | **-4.6%** (-6.5 to -2.7) |
| EPL | 69 | 2,456 | $11.04M | **-0.0%** (-5.8 to +5.2) |
| Champions League | 57 | 2,365 | $5.21M | **+10.1%** (-6.0 to +29.1) |
| MLS | 88 | 1,450 | $3.55M | **+4.5%** (-6.8 to +13.5) |
| La Liga | 52 | 1,218 | $3.18M | **+2.8%** (-11.9 to +20.7) |
| Serie A | 63 | 1,668 | $4.80M | **+8.2%** (+2.4 to +14.5) |
| PGA | 43 | 1,051 | $1.47M | **-3.2%** (-20.9 to +24.0) |
| Bundesliga | 41 | 944 | $4.55M | **+0.2%** (-6.1 to +5.4) |
| Europa League | 44 | 772 | $1.53M | **-3.1%** (-30.6 to +17.2) |
| UEFA Nations League | 30 | 441 | $0.64M | **-12.2%** (-33.3 to +12.4) |
| Ligue 1 | 40 | 563 | $1.57M | **+13.3%** (+3.2 to +27.3) |
| Liga MX | 30 | 697 | $1.70M | **-11.2%** (-19.6 to +4.3) |
| Counter Strike 2 | 21 | 1,203 | $0.91M | **+7.1%** (-16.2 to +24.6) |
| KBO | 6 | 95 | $0.10M | **-6.3%** (too few games) |
| NPB | 8 | 113 | $0.07M | **-7.5%** (too few games) |
| Dota 2 | 14 | 542 | $0.52M | **-0.6%** (too few games) |
| NASCAR | 3 | 4 | $0.00M | **-100.0%** (too few games) |
| Valorant | 1 | 148 | $0.11M | **+11.0%** (too few games) |
| F1 | 4 | 36 | $0.01M | **+156.1%** (too few games) |

## NCAAB: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| SPREAD | 1,953 | 1,865,979 | $56.30M | **-1.2%** (-2.9 to +0.7) |
| TOTAL | 1,952 | 2,140,704 | $47.73M | **-1.3%** (-3.1 to +0.6) |
| MONEY | 1,831 | 362,077 | $33.89M | **-0.9%** (-2.9 to +1.2) |
| TOTAL_1H | 1,539 | 23,550 | $1.98M | **-1.7%** (-5.1 to +1.9) |
| SPREAD_1H | 1,241 | 10,955 | $0.91M | **-9.6%** (-14.1 to -5.3) |
| MONEY_1H | 738 | 3,744 | $0.39M | **-11.7%** (-18.8 to -4.2) |
| TEAM_TOTAL | 1,219 | 9,843 | $0.33M | **-5.7%** (-12.2 to +0.6) |
| TEAM_TOTAL_1H | 90 | 240 | $0.01M | **-12.8%** (-32.3 to +7.5) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 854 | 16,523 | $0.88M | **+5.9%** (+0.4 to +11.0) |
| 6-24 h | 1,946 | 1,506,872 | $39.23M | **-2.4%** (-4.3 to -0.6) |
| 1-6 h | 1,953 | 1,947,392 | $51.81M | **-0.6%** (-2.4 to +1.1) |
| 15-60 min | 1,953 | 632,258 | $27.81M | **-1.4%** (-3.5 to +0.8) |
| last 15 min | 1,952 | 314,047 | $21.81M | **-0.8%** (-3.2 to +1.7) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 1,954 | 3,806,552 | $7.21M | **-1.9%** (-3.4 to -0.3) |
| $25-250 | 1,954 | 493,784 | $42.46M | **-0.7%** (-1.6 to +0.3) |
| $250 and over | 1,953 | 116,756 | $91.87M | **-1.5%** (-3.0 to +0.0) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 1,350 | 43,726 | $0.62M | **-11.5%** (-42.8 to +23.8) |
| 20-40c | 1,834 | 321,532 | $5.39M | **+10.6%** (-1.7 to +22.9) |
| 40-60c | 1,954 | 3,873,244 | $117.00M | **-1.3%** (-2.5 to +0.0) |
| 60-80c | 1,881 | 145,211 | $10.82M | **-7.3%** (-13.3 to -1.5) |
| over 80c | 1,369 | 33,379 | $7.70M | **+0.6%** (-2.2 to +3.2) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 1,954 | 966,228 | $43.18M | **+2.7%** (-2.7 to +8.3) |
| HOME | 1,954 | 1,276,527 | $48.31M | **-4.7%** (-9.3 to -0.1) |
| OVER | 1,952 | 1,229,244 | $24.77M | **+0.4%** (-4.4 to +5.1) |
| UNDER | 1,952 | 945,093 | $25.28M | **-3.0%** (-8.2 to +2.2) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,953 | 741,421 | $30.27M | **-0.1%** (-2.3 to +2.1) |
| within 2 points | 1,930 | 911,972 | $20.88M | **-2.6%** (-4.9 to -0.3) |
| 2.5 to 5 points | 1,809 | 144,970 | $3.44M | **-3.5%** (-7.4 to +0.6) |
| over 5 points | 1,569 | 67,616 | $1.71M | **+1.7%** (-2.1 to +5.2) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,952 | 732,289 | $20.68M | **-1.3%** (-3.9 to +1.1) |
| within 2 points | 1,940 | 932,635 | $20.90M | **-1.9%** (-4.2 to +0.3) |
| 2.5 to 5 points | 1,806 | 361,418 | $5.00M | **+1.5%** (-2.1 to +5.0) |
| over 5 points | 1,478 | 114,362 | $1.15M | **-2.6%** (-9.7 to +4.5) |

| TOTAL_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,539 | 16,168 | $1.57M | **-2.1%** (-6.0 to +1.8) |
| within 2 points | 893 | 6,808 | $0.40M | **-0.5%** (-6.0 to +5.0) |
| 2.5 to 5 points | 42 | 208 | $0.01M | **-2.1%** (-30.9 to +28.2) |
| over 5 points | 24 | 366 | $0.00M | **+50.4%** (-9.9 to +124.5) |

| SPREAD_1H: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,241 | 7,990 | $0.78M | **-10.9%** (-15.9 to -5.5) |
| within 2 points | 491 | 2,596 | $0.12M | **-2.1%** (-9.6 to +5.4) |
| 2.5 to 5 points | 108 | 354 | $0.01M | **+6.4%** (-15.9 to +29.3) |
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
| SPREAD | 1,953 | 2,058,923 | $55.03M | **+1.2%** (-0.6 to +3.0) |
| TOTAL | 1,952 | 2,276,032 | $47.61M | **+1.3%** (-0.6 to +3.2) |
| MONEY | 1,831 | 461,946 | $35.32M | **+0.9%** (-1.2 to +2.9) |
| TOTAL_1H | 1,539 | 31,767 | $1.93M | **+1.8%** (-1.8 to +5.3) |
| SPREAD_1H | 1,241 | 16,290 | $0.84M | **+10.4%** (+5.6 to +15.3) |
| MONEY_1H | 738 | 5,059 | $0.37M | **+12.4%** (+4.7 to +20.0) |
| TEAM_TOTAL | 1,219 | 12,772 | $0.30M | **+6.3%** (-0.5 to +13.7) |
| TEAM_TOTAL_1H | 90 | 439 | $0.01M | **+16.9%** (-10.7 to +42.7) |

## NCAAWB: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 771 | 7,949 | $0.27M | **-5.3%** (-10.7 to -0.4) |
| SPREAD | 544 | 4,541 | $0.15M | **-1.5%** (-15.4 to +11.6) |
| TOTAL | 398 | 2,448 | $0.08M | **+8.8%** (-3.5 to +20.6) |
| SPREAD_1H | 3 | 36 | $0.00M | **+38.3%** (too few games) |
| TOTAL_1H | 2 | 5 | $0.00M | **+64.4%** (too few games) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 111 | 549 | $0.00M | **+3.3%** (-27.5 to +28.1) |
| 6-24 h | 514 | 3,160 | $0.09M | **-13.7%** (-28.6 to +2.8) |
| 1-6 h | 736 | 5,838 | $0.18M | **+1.6%** (-5.5 to +8.5) |
| 15-60 min | 543 | 3,004 | $0.13M | **+3.1%** (-5.6 to +11.8) |
| last 15 min | 459 | 2,428 | $0.10M | **-4.8%** (-14.9 to +5.5) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 913 | 10,966 | $0.08M | **-9.3%** (-14.8 to -3.9) |
| $25-250 | 596 | 3,758 | $0.29M | **-3.3%** (-9.4 to +2.6) |
| $250 and over | 133 | 255 | $0.13M | **+5.5%** (-6.3 to +17.0) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 321 | 1,613 | $0.01M | **-54.4%** (-73.3 to -31.3) |
| 20-40c | 312 | 1,810 | $0.05M | **-36.0%** (-60.1 to -6.5) |
| 40-60c | 661 | 7,452 | $0.26M | **-0.4%** (-9.4 to +8.8) |
| 60-80c | 434 | 2,632 | $0.10M | **+8.7%** (-2.6 to +18.4) |
| over 80c | 270 | 1,472 | $0.08M | **+6.0%** (+2.6 to +8.9) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 761 | 6,126 | $0.20M | **-7.5%** (-19.7 to +3.7) |
| HOME | 727 | 6,400 | $0.22M | **-0.8%** (-14.3 to +11.4) |
| OVER | 304 | 1,098 | $0.03M | **+12.9%** (-11.4 to +32.1) |
| UNDER | 261 | 1,355 | $0.04M | **+5.7%** (-14.8 to +25.9) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 544 | 2,840 | $0.11M | **-3.4%** (-19.0 to +12.6) |
| within 2 points | 155 | 770 | $0.02M | **+20.5%** (+5.2 to +32.7) |
| 2.5 to 5 points | 146 | 598 | $0.01M | **-26.3%** (-47.3 to -2.0) |
| over 5 points | 75 | 333 | $0.00M | **-8.5%** (-23.6 to +9.3) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 398 | 1,885 | $0.07M | **+11.5%** (-1.3 to +24.2) |
| within 2 points | 77 | 234 | $0.00M | **+18.3%** (-11.2 to +41.6) |
| 2.5 to 5 points | 84 | 258 | $0.00M | **-32.0%** (-47.8 to -14.6) |
| over 5 points | 39 | 71 | $0.00M | **-35.2%** (-68.5 to -6.5) |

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
| MONEY | 771 | 12,031 | $0.31M | **+4.6%** (+0.4 to +9.0) |
| SPREAD | 544 | 5,873 | $0.14M | **+1.6%** (-11.4 to +14.5) |
| TOTAL | 398 | 3,237 | $0.08M | **-9.2%** (-21.6 to +4.6) |
| SPREAD_1H | 3 | 38 | $0.00M | **-32.6%** (too few games) |
| TOTAL_1H | 2 | 6 | $0.00M | **-52.7%** (too few games) |

## Coverage

| league | stake on looked-up markets | settled win/loss | voided |
|---|---|---|---|
| NCAAB | $470.09M | 99.9% | 0.1% |
| ATP | $309.14M | 99.3% | 0.7% |
| WTA | $139.48M | 99.1% | 0.9% |
| NFL | $74.78M | 99.5% | 0.3% |
| NCAAF | $49.14M | 99.9% | 0.0% |
| NBA | $37.93M | 99.4% | 0.5% |
| MLB | $28.14M | 99.3% | 0.7% |
| NHL | $14.37M | 99.9% | 0.1% |
| NCAAWB | $9.24M | 100.0% | 0.0% |
| WNBA | $4.32M | 99.8% | 0.2% |
| UFC | $2.92M | 98.6% | 1.4% |
| EPL | $1.66M | 99.9% | 0.1% |
| Champions League | $1.36M | 100.0% | 0.0% |
| MLS | $1.09M | 100.0% | 0.0% |
| Serie A | $0.87M | 100.0% | 0.0% |
| La Liga | $0.86M | 99.2% | 0.8% |
| PGA | $0.62M | 96.0% | 4.0% |
| Bundesliga | $0.61M | 99.9% | 0.0% |
| Europa League | $0.33M | 100.0% | 0.0% |
| Ligue 1 | $0.26M | 100.0% | 0.0% |
| Liga MX | $0.24M | 100.0% | 0.0% |
| UEFA Nations League | $0.16M | 100.0% | 0.0% |
| Counter Strike 2 | $0.13M | 100.0% | 0.0% |
| Dota 2 | $0.06M | 100.0% | 0.0% |
| KBO | $0.02M | 94.1% | 5.9% |
| Valorant | $0.01M | 100.0% | 0.0% |
| NPB | $0.01M | 100.0% | 0.0% |
| NASCAR | $0.01M | 100.0% | 0.0% |
| Boxing | $0.00M | 100.0% | 0.0% |
| F1 | $0.00M | 100.0% | 0.0% |
