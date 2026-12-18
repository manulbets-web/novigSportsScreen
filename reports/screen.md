# Novig screen: who makes money, by league and market

A trade has a taker (who took a posted price) and a maker (who posted it). A contract pays $1 if its outcome wins, so a side's profit is contracts x result - cost. Returns are profit / stake, before fees. Intervals are 90% and resample games.
Voided markets (paid at a fair value) and unsettled ones are left out.

## 1. Every league, before the start

Takers' return on trades made before the event's start time. Leagues other than the targets are a fixed 1-in-20 sample of markets; their stake is scaled up by 20 here.

| league | games | trades | stake | takers' return (90% interval) | fee before start |
|---|---|---|---|---|---|
| ATP | 3,800 | 333,429 | $29.59M | **-1.6%** (-3.1 to -0.1) | WHEN_LIVE, 0.03 |
| WTA | 2,135 | 169,006 | $14.85M | **-1.6%** (-3.3 to +0.1) | WHEN_LIVE, 0.03 |

In play (at or after the start time), takers:

| league | games | trades | stake | takers' return (90% interval) |
|---|---|---|---|---|
| ATP | 3,872 | 943,843 | $119.18M | **-1.9%** (-2.6 to -1.3) |
| WTA | 2,164 | 422,859 | $53.34M | **-1.2%** (-2.1 to -0.3) |

## ATP: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 3,764 | 233,953 | $22.45M | **-2.0%** (-4.0 to -0.2) |
| SPREAD | 2,682 | 41,451 | $3.39M | **-0.7%** (-4.3 to +2.7) |
| TOTAL | 2,691 | 41,772 | $2.45M | **+1.7%** (-2.3 to +5.9) |
| SET_SPREAD | 1,060 | 7,743 | $0.69M | **+2.1%** (-5.5 to +9.7) |
| FIRST_SET_MONEYLINE | 895 | 3,350 | $0.20M | **+1.1%** (-6.6 to +8.6) |
| TOTAL_SETS | 899 | 3,358 | $0.19M | **+1.0%** (-9.4 to +10.9) |
| PLAYER_GAMES_WON | 69 | 891 | $0.13M | **-44.6%** (-46.3 to -42.0) |
| WINNER | 1 | 911 | $0.10M | **+1.1%** (too few games) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 863 | 20,014 | $1.42M | **-0.5%** (-4.8 to +3.8) |
| 6-24 h | 3,240 | 113,497 | $8.08M | **-0.2%** (-2.4 to +2.0) |
| 1-6 h | 3,607 | 129,580 | $11.43M | **-1.8%** (-5.2 to +1.3) |
| 15-60 min | 3,080 | 44,942 | $5.11M | **-2.5%** (-5.5 to +0.7) |
| last 15 min | 2,587 | 25,396 | $3.55M | **-3.3%** (-6.9 to +0.7) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 3,781 | 217,027 | $1.98M | **+1.0%** (-1.3 to +3.4) |
| $25-250 | 3,295 | 92,367 | $8.16M | **-0.3%** (-1.8 to +1.2) |
| $250 and over | 2,151 | 24,035 | $19.45M | **-2.4%** (-5.0 to -0.1) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 751 | 11,547 | $0.32M | **-5.0%** (-43.1 to +41.8) |
| 20-40c | 2,407 | 54,356 | $3.54M | **-5.1%** (-21.4 to +13.1) |
| 40-60c | 3,283 | 201,953 | $15.73M | **-1.8%** (-3.8 to +0.2) |
| 60-80c | 2,605 | 53,390 | $7.90M | **+0.1%** (-11.7 to +9.4) |
| over 80c | 829 | 12,183 | $2.10M | **-0.3%** (-6.8 to +5.0) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 3,633 | 141,265 | $13.06M | **-9.5%** (-17.3 to -1.7) |
| HOME | 3,635 | 145,232 | $13.67M | **+5.7%** (-0.4 to +12.1) |
| NO | 1 | 220 | $0.07M | **+19.3%** (too few games) |
| OVER | 2,468 | 29,994 | $1.88M | **+0.2%** (-7.1 to +7.4) |
| UNDER | 2,067 | 16,027 | $0.88M | **-1.8%** (-11.6 to +7.8) |
| YES | 1 | 691 | $0.03M | **-44.8%** (too few games) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 2,682 | 28,230 | $2.63M | **-1.7%** (-5.8 to +2.3) |
| within 2 points | 1,624 | 12,939 | $0.76M | **+2.5%** (-3.3 to +8.4) |
| 2.5 to 5 points | 109 | 282 | $0.01M | **+9.5%** (-9.3 to +29.8) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 2,691 | 24,690 | $1.69M | **+0.9%** (-3.9 to +5.9) |
| within 2 points | 1,820 | 16,450 | $0.73M | **+2.1%** (-3.1 to +7.8) |
| 2.5 to 5 points | 177 | 613 | $0.03M | **+35.9%** (+19.3 to +48.3) |
| over 5 points | 5 | 19 | $0.00M | **+37.5%** (too few games) |

Return by market and time before start (stake in brackets):

| market | over a day | 6-24 h | 1-6 h | 15-60 min | last 15 min |
|---|---|---|---|---|---|
| MONEY | -0.3% ($1.05M) | -0.6% ($6.25M) | -2.8% ($8.67M) | -2.7% ($3.79M) | -2.7% ($2.68M) |
| SPREAD | +8.9% ($0.10M) | -2.9% ($0.84M) | -0.1% ($1.33M) | +0.9% ($0.66M) | -2.7% ($0.46M) |
| TOTAL | -8.9% ($0.14M) | +8.2% ($0.69M) | +7.0% ($0.88M) | -9.2% ($0.44M) | -7.9% ($0.29M) |
| SET_SPREAD | +11.3% ($0.01M) | +14.3% ($0.15M) | -3.7% ($0.34M) | +8.9% ($0.13M) | -10.3% ($0.06M) |
| FIRST_SET_MONEYLINE | +25.9% ($0.01M) | -1.9% ($0.03M) | +4.2% ($0.07M) | +0.3% ($0.05M) | -4.1% ($0.04M) |
| TOTAL_SETS | -41.5% ($0.01M) | +1.5% ($0.05M) | +5.5% ($0.09M) | -6.1% ($0.03M) | +14.3% ($0.01M) |
| PLAYER_GAMES_WON | -46.9% ($0.00M) | -46.4% ($0.07M) | -42.2% ($0.05M) | -49.8% ($0.00M) | -40.7% ($0.00M) |
| WINNER | +1.1% ($0.10M) |  |  |  |  |

Closing prices (the mid between takers' prices on the two outcomes in the last 15 minutes). A slope of 1 means closing prices are right on average; above 1, favourites win more often than priced.

| market | markets | mean spread | slope (se) |
|---|---|---|---|
| MONEY | 1,152 | 1.4c | 1.03 (0.09) |
| SPREAD | 329 | 1.7c | 0.27 (0.57) |
| TOTAL | 263 | 1.7c | 0.18 (0.72) |

Takers who traded more than 15 minutes before the start paid, on average, 0.9% more than the closing mid (stake-weighted, markets with a close).

### ATP: makers before the start

| makers, by market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 3,764 | 300,900 | $22.11M | **+2.1%** (+0.2 to +4.1) |
| SPREAD | 2,682 | 51,004 | $3.21M | **+0.7%** (-2.9 to +4.4) |
| TOTAL | 2,691 | 48,874 | $2.42M | **-1.8%** (-5.9 to +2.5) |
| SET_SPREAD | 1,060 | 9,197 | $0.66M | **-2.2%** (-9.7 to +6.0) |
| FIRST_SET_MONEYLINE | 895 | 3,886 | $0.18M | **-1.2%** (-9.1 to +7.1) |
| TOTAL_SETS | 899 | 3,679 | $0.20M | **-1.0%** (-11.0 to +9.4) |
| PLAYER_GAMES_WON | 69 | 966 | $0.01M | **+423.5%** (+276.4 to +617.2) |
| WINNER | 1 | 1,024 | $0.23M | **-0.5%** (too few games) |

## WTA: takers before the start

| market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 2,109 | 110,782 | $10.32M | **-0.7%** (-2.7 to +1.4) |
| SPREAD | 1,861 | 23,362 | $2.18M | **-6.2%** (-10.1 to -2.3) |
| TOTAL | 1,877 | 28,096 | $1.82M | **+1.0%** (-4.7 to +6.4) |
| SET_SPREAD | 712 | 3,241 | $0.27M | **-5.7%** (-13.5 to +1.8) |
| FIRST_SET_MONEYLINE | 634 | 1,809 | $0.16M | **-11.0%** (-19.5 to -2.4) |
| PLAYER_GAMES_WON | 41 | 331 | $0.05M | **-43.2%** (-46.1 to -36.7) |
| TOTAL_SETS | 464 | 1,098 | $0.05M | **+16.3%** (+0.9 to +30.9) |
| WINNER | 1 | 287 | $0.01M | **-37.2%** (too few games) |

| time before start | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| over a day | 694 | 8,575 | $0.55M | **-1.9%** (-8.4 to +4.8) |
| 6-24 h | 1,954 | 59,150 | $4.16M | **-1.0%** (-3.9 to +1.7) |
| 1-6 h | 2,084 | 65,128 | $5.48M | **-2.0%** (-4.7 to +0.8) |
| 15-60 min | 1,849 | 22,165 | $2.57M | **-2.2%** (-6.8 to +2.3) |
| last 15 min | 1,587 | 13,988 | $2.09M | **-1.0%** (-5.7 to +3.7) |

| trade size | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under $25 | 2,129 | 109,173 | $1.02M | **-0.6%** (-2.4 to +1.5) |
| $25-250 | 2,019 | 47,636 | $4.17M | **-1.1%** (-2.8 to +0.8) |
| $250 and over | 1,601 | 12,197 | $9.67M | **-2.0%** (-4.5 to +0.4) |

| price paid | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| under 20c | 485 | 5,484 | $0.14M | **-14.8%** (-45.4 to +20.0) |
| 20-40c | 1,453 | 25,229 | $1.57M | **+7.7%** (-6.3 to +22.5) |
| 40-60c | 2,043 | 111,822 | $8.72M | **-2.3%** (-4.5 to +0.2) |
| 60-80c | 1,532 | 21,479 | $3.53M | **-3.1%** (-11.1 to +4.5) |
| over 80c | 485 | 4,992 | $0.89M | **-3.4%** (-11.4 to +3.3) |

| outcome bought | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| AWAY | 2,086 | 68,759 | $6.38M | **+10.0%** (+2.7 to +16.8) |
| HOME | 2,067 | 70,435 | $6.55M | **-13.4%** (-20.1 to -6.3) |
| NO | 1 | 17 | $0.00M | **-13.6%** (too few games) |
| OVER | 1,709 | 18,096 | $1.19M | **-0.2%** (-9.2 to +8.4) |
| UNDER | 1,579 | 11,429 | $0.72M | **+0.9%** (-11.0 to +12.3) |
| YES | 1 | 270 | $0.01M | **-43.9%** (too few games) |

| SPREAD: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,861 | 15,318 | $1.67M | **-7.3%** (-11.8 to -2.5) |
| within 2 points | 1,330 | 7,788 | $0.50M | **-2.3%** (-8.1 to +4.4) |
| 2.5 to 5 points | 108 | 252 | $0.01M | **-15.2%** (-41.8 to +14.1) |
| over 5 points | 1 | 4 | $0.00M | **-49.5%** (too few games) |

| TOTAL: distance from the most-traded line | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| main line | 1,877 | 16,123 | $1.29M | **+1.1%** (-5.4 to +7.3) |
| within 2 points | 1,401 | 11,395 | $0.50M | **+0.3%** (-6.8 to +7.4) |
| 2.5 to 5 points | 163 | 422 | $0.02M | **+1.9%** (-20.9 to +23.6) |
| over 5 points | 8 | 156 | $0.01M | **+34.8%** (too few games) |

Return by market and time before start (stake in brackets):

| market | over a day | 6-24 h | 1-6 h | 15-60 min | last 15 min |
|---|---|---|---|---|---|
| MONEY | -3.5% ($0.34M) | +0.4% ($3.12M) | -1.9% ($3.67M) | -1.5% ($1.76M) | +1.7% ($1.43M) |
| SPREAD | -0.4% ($0.07M) | -8.0% ($0.47M) | -4.0% ($0.90M) | -9.9% ($0.40M) | -6.4% ($0.34M) |
| TOTAL | +5.2% ($0.11M) | -1.6% ($0.46M) | +3.3% ($0.71M) | +0.8% ($0.30M) | -2.4% ($0.24M) |
| SET_SPREAD | -9.1% ($0.01M) | -3.3% ($0.06M) | -9.0% ($0.12M) | +7.6% ($0.06M) | -20.8% ($0.03M) |
| FIRST_SET_MONEYLINE | +1.2% ($0.00M) | +12.0% ($0.02M) | -19.3% ($0.05M) | -5.6% ($0.04M) | -20.3% ($0.04M) |
| PLAYER_GAMES_WON | +130.1% ($0.00M) | -42.4% ($0.03M) | -46.1% ($0.01M) | -38.8% ($0.00M) | -47.3% ($0.01M) |
| TOTAL_SETS | +25.4% ($0.00M) | +3.8% ($0.01M) | +2.8% ($0.02M) | +60.7% ($0.01M) | +7.4% ($0.00M) |
| WINNER | -37.2% ($0.01M) |  |  |  |  |

Closing prices (the mid between takers' prices on the two outcomes in the last 15 minutes). A slope of 1 means closing prices are right on average; above 1, favourites win more often than priced.

| market | markets | mean spread | slope (se) |
|---|---|---|---|
| MONEY | 708 | 1.5c | 1.01 (0.11) |

Takers who traded more than 15 minutes before the start paid, on average, 1.0% more than the closing mid (stake-weighted, markets with a close).

### WTA: makers before the start

| makers, by market | games | trades | stake | return (90% interval) |
|---|---|---|---|---|
| MONEY | 2,109 | 143,162 | $10.26M | **+0.7%** (-1.4 to +2.8) |
| SPREAD | 1,861 | 28,470 | $2.08M | **+6.5%** (+2.4 to +10.5) |
| TOTAL | 1,877 | 32,118 | $1.81M | **-1.0%** (-6.5 to +4.7) |
| SET_SPREAD | 712 | 3,531 | $0.27M | **+5.7%** (-2.4 to +13.9) |
| FIRST_SET_MONEYLINE | 634 | 2,106 | $0.17M | **+10.4%** (+1.9 to +18.6) |
| PLAYER_GAMES_WON | 41 | 353 | $0.01M | **+341.5%** (+184.2 to +500.9) |
| TOTAL_SETS | 464 | 1,158 | $0.05M | **-14.2%** (-27.1 to -0.6) |
| WINNER | 1 | 307 | $0.09M | **+4.2%** (too few games) |

## Coverage

| league | stake on looked-up markets | settled win/loss | voided |
|---|---|---|---|
| ATP | $306.99M | 99.3% | 0.7% |
| WTA | $139.07M | 99.1% | 0.9% |
