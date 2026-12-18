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

## Coverage

| league | stake on looked-up markets | settled win/loss | voided |
|---|---|---|---|
| ATP | $306.99M | 99.3% | 0.7% |
| WTA | $139.07M | 99.1% | 0.9% |
