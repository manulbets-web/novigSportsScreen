# Crowd rank of the price (CRV) against closing line value (CLV)

Novig, every league, pre-start trades 3 Aug to 16 Dec 2026. Method: `scripts/crv_report.py`, `screen/crv.py`.

## Coverage

| market                     |   positions |   stake_m |   games |   crv_pct |   clv_pct |   width_c |   move_c |
|:---------------------------|------------:|----------:|--------:|----------:|----------:|----------:|---------:|
| Main lines                 |     4504394 |     268.6 |    5199 |       100 |        82 |       0.9 |      2.2 |
| Alternate lines            |     5139004 |     108.4 |    3081 |        97 |        47 |       0.6 |      2.4 |
| Halves and team totals     |      148150 |      11.8 |    2711 |        71 |        54 |       1.9 |      0.5 |
| Player props               |      647806 |      35.7 |    2041 |        91 |        53 |       1.1 |      1.3 |
| Tennis                     |     1005884 |      88.3 |    5935 |        87 |        64 |       1.4 |      1.2 |
| Soccer, UFC, golf, esports |       65128 |       6.8 |     950 |        91 |        68 |       0.9 |      1.6 |
| All                        |    11510366 |     519.6 |   12931 |        97 |        63 |       0.8 |      2.1 |

## Which benchmark forecasts results better

| group                      | dimension   |   markets |   games |   logloss_crowd |   logloss_close |   close_better |   lo |   hi |
|:---------------------------|:------------|----------:|--------:|----------------:|----------------:|---------------:|-----:|-----:|
| All markets                | all         |     16467 |    6162 |           0.661 |           0.66  |            0.6 |  0.1 |  1.1 |
| Main lines                 | market      |      5058 |    2694 |           0.65  |           0.649 |            0.6 | -0.1 |  1.4 |
| Alternate lines            | market      |      4921 |    1738 |           0.683 |           0.682 |            0.8 | -0.1 |  1.8 |
| Halves and team totals     | market      |      1048 |     670 |           0.694 |           0.696 |           -1.6 | -3.2 | -0.1 |
| Player props               | market      |      1836 |     962 |           0.637 |           0.636 |            1.1 | -0.3 |  2.5 |
| Tennis                     | market      |      3382 |    2377 |           0.65  |           0.649 |            0.6 | -0.4 |  1.5 |
| Soccer, UFC, golf, esports | market      |       222 |     208 |           0.621 |           0.621 |           -0   | -3.6 |  3.6 |
| Close width up to 1c       | width       |      8447 |    3902 |           0.648 |           0.646 |            1.1 |  0.4 |  1.7 |
| Close width 1-3c           | width       |      6590 |    4023 |           0.675 |           0.675 |            0.1 | -0.5 |  0.7 |
| Close width over 3c        | width       |      1430 |    1048 |           0.673 |           0.673 |           -0   | -2.4 |  2.4 |
| Line moved under 2c        | move        |     10215 |    5016 |           0.65  |           0.65  |           -0.2 | -0.5 |  0.2 |
| Line moved 2-5c            | move        |      4676 |    2821 |           0.679 |           0.678 |            0.7 | -0.2 |  1.5 |
| Line moved over 5c         | move        |      1576 |    1098 |           0.678 |           0.673 |            5.1 |  1.5 |  8.7 |

## Out of sample: does a metric on half the games predict ROI on the other half

| group                  | dimension   | metric               |   bettor_types |     r |    lo |   hi |   stability | key                                           |
|:-----------------------|:------------|:---------------------|---------------:|------:|------:|-----:|------------:|:----------------------------------------------|
| All takers             | all         | CRV                  |            457 |  0.09 |  0.02 | 0.15 |        0.65 | All takers / CRV                              |
| All takers             | all         | CLV                  |            457 |  0.09 |  0.03 | 0.16 |        0.47 | All takers / CLV                              |
| All takers             | all         | CRV and CLV together |            457 |  0.1  |  0.04 | 0.17 |      nan    | All takers / CRV and CLV together             |
| All takers             | all         | Past ROI             |            457 |  0.01 | -0.07 | 0.07 |        0.01 | All takers / Past ROI                         |
| Main lines             | market      | CRV                  |            134 |  0.11 | -0.01 | 0.25 |        0.64 | Main lines / CRV                              |
| Main lines             | market      | CLV                  |            134 |  0.11 | -0.02 | 0.22 |        0.27 | Main lines / CLV                              |
| Main lines             | market      | CRV and CLV together |            134 |  0.12 |  0.02 | 0.25 |      nan    | Main lines / CRV and CLV together             |
| Main lines             | market      | Past ROI             |            134 |  0.03 | -0.09 | 0.15 |        0.03 | Main lines / Past ROI                         |
| Alternate lines        | market      | CRV                  |             31 | -0.03 | -0.31 | 0.31 |        0.74 | Alternate lines / CRV                         |
| Alternate lines        | market      | CLV                  |             31 | -0.01 | -0.28 | 0.24 |        0.65 | Alternate lines / CLV                         |
| Alternate lines        | market      | CRV and CLV together |             31 |  0.01 | -0.25 | 0.26 |      nan    | Alternate lines / CRV and CLV together        |
| Alternate lines        | market      | Past ROI             |             31 |  0.06 | -0.16 | 0.22 |        0.06 | Alternate lines / Past ROI                    |
| Halves and team totals | market      | CRV                  |             35 |  0.27 | -0.05 | 0.53 |        0.72 | Halves and team totals / CRV                  |
| Halves and team totals | market      | CLV                  |             35 |  0.16 | -0.09 | 0.37 |        0.52 | Halves and team totals / CLV                  |
| Halves and team totals | market      | CRV and CLV together |             35 |  0.24 | -0.02 | 0.48 |      nan    | Halves and team totals / CRV and CLV together |
| Halves and team totals | market      | Past ROI             |             35 | -0.17 | -0.43 | 0.11 |       -0.17 | Halves and team totals / Past ROI             |
| Player props           | market      | CRV                  |            137 |  0.01 | -0.15 | 0.14 |        0.34 | Player props / CRV                            |
| Player props           | market      | CLV                  |            137 |  0.02 | -0.1  | 0.17 |        0.18 | Player props / CLV                            |
| Player props           | market      | CRV and CLV together |            137 |  0.01 | -0.11 | 0.13 |      nan    | Player props / CRV and CLV together           |
| Player props           | market      | Past ROI             |            137 | -0.02 | -0.16 | 0.13 |       -0.02 | Player props / Past ROI                       |
| Tennis                 | market      | CRV                  |            104 |  0.12 | -0.02 | 0.24 |        0.72 | Tennis / CRV                                  |
| Tennis                 | market      | CLV                  |            104 |  0.11 | -0.05 | 0.25 |        0.55 | Tennis / CLV                                  |
| Tennis                 | market      | CRV and CLV together |            104 |  0.13 |  0.01 | 0.25 |      nan    | Tennis / CRV and CLV together                 |
| Tennis                 | market      | Past ROI             |            104 |  0.06 | -0.04 | 0.2  |        0.06 | Tennis / Past ROI                             |
| Close width up to 1c   | width       | CRV                  |            294 |  0.09 |  0.02 | 0.19 |        0.5  | Close width up to 1c / CRV                    |
| Close width up to 1c   | width       | CLV                  |            294 |  0.1  |  0.02 | 0.18 |        0.28 | Close width up to 1c / CLV                    |
| Close width up to 1c   | width       | CRV and CLV together |            294 |  0.11 |  0.03 | 0.19 |      nan    | Close width up to 1c / CRV and CLV together   |
| Close width up to 1c   | width       | Past ROI             |            294 | -0.02 | -0.12 | 0.08 |       -0.02 | Close width up to 1c / Past ROI               |
| Close width 1-3c       | width       | CRV                  |            194 |  0    | -0.12 | 0.13 |        0.79 | Close width 1-3c / CRV                        |
| Close width 1-3c       | width       | CLV                  |            194 |  0.03 | -0.12 | 0.16 |        0.42 | Close width 1-3c / CLV                        |
| Close width 1-3c       | width       | CRV and CLV together |            194 |  0.02 | -0.11 | 0.14 |      nan    | Close width 1-3c / CRV and CLV together       |
| Close width 1-3c       | width       | Past ROI             |            194 |  0.03 | -0.06 | 0.1  |        0.03 | Close width 1-3c / Past ROI                   |
| Close width over 3c    | width       | CRV                  |             88 |  0.18 |  0.04 | 0.31 |        0.77 | Close width over 3c / CRV                     |
| Close width over 3c    | width       | CLV                  |             88 |  0.16 |  0    | 0.34 |        0.63 | Close width over 3c / CLV                     |
| Close width over 3c    | width       | CRV and CLV together |             88 |  0.18 |  0.03 | 0.33 |      nan    | Close width over 3c / CRV and CLV together    |
| Close width over 3c    | width       | Past ROI             |             88 | -0.03 | -0.14 | 0.12 |       -0.03 | Close width over 3c / Past ROI                |
| Line moved under 2c    | move        | CRV                  |            372 |  0.07 |  0    | 0.14 |        0.59 | Line moved under 2c / CRV                     |
| Line moved under 2c    | move        | CLV                  |            372 |  0.07 | -0.01 | 0.15 |        0.58 | Line moved under 2c / CLV                     |
| Line moved under 2c    | move        | CRV and CLV together |            372 |  0.08 |  0.01 | 0.15 |      nan    | Line moved under 2c / CRV and CLV together    |
| Line moved under 2c    | move        | Past ROI             |            372 | -0.04 | -0.12 | 0.04 |       -0.04 | Line moved under 2c / Past ROI                |
| Line moved 2-5c        | move        | CRV                  |            106 | -0.01 | -0.2  | 0.13 |        0.77 | Line moved 2-5c / CRV                         |
| Line moved 2-5c        | move        | CLV                  |            106 | -0.05 | -0.19 | 0.08 |        0.37 | Line moved 2-5c / CLV                         |
| Line moved 2-5c        | move        | CRV and CLV together |            106 | -0.04 | -0.2  | 0.1  |      nan    | Line moved 2-5c / CRV and CLV together        |
| Line moved 2-5c        | move        | Past ROI             |            106 | -0.05 | -0.22 | 0.09 |       -0.05 | Line moved 2-5c / Past ROI                    |
| Line moved over 5c     | move        | CRV                  |             74 |  0.07 | -0.08 | 0.23 |        0.57 | Line moved over 5c / CRV                      |
| Line moved over 5c     | move        | CLV                  |             74 |  0.17 |  0.01 | 0.32 |        0.32 | Line moved over 5c / CLV                      |
| Line moved over 5c     | move        | CRV and CLV together |             74 |  0.14 | -0.02 | 0.29 |      nan    | Line moved over 5c / CRV and CLV together     |
| Line moved over 5c     | move        | Past ROI             |             74 |  0.11 | -0.01 | 0.27 |        0.11 | Line moved over 5c / Past ROI                 |
| All makers             | role        | CRV                  |            472 |  0.11 |  0.04 | 0.19 |        0.65 | All makers / CRV                              |
| All makers             | role        | CLV                  |            472 |  0.12 |  0.06 | 0.19 |        0.51 | All makers / CLV                              |
| All makers             | role        | CRV and CLV together |            472 |  0.13 |  0.07 | 0.19 |      nan    | All makers / CRV and CLV together             |
| All makers             | role        | Past ROI             |            472 |  0.04 | -0.01 | 0.12 |        0.04 | All makers / Past ROI                         |

## Where the money comes from

| key                                 | market                     | role   |   stake_m |   roi_pct |   side_pct |   price_pct |
|:------------------------------------|:---------------------------|:-------|----------:|----------:|-----------:|------------:|
| Main lines / Makers                 | Main lines                 | Makers |     134.1 |       0.8 |        0.4 |         0.4 |
| Main lines / Takers                 | Main lines                 | Takers |     134.5 |      -0.8 |       -0.4 |        -0.4 |
| Alternate lines / Makers            | Alternate lines            | Makers |      53.7 |       1.7 |        1.3 |         0.4 |
| Alternate lines / Takers            | Alternate lines            | Takers |      54.7 |      -1.7 |       -1.3 |        -0.4 |
| Halves and team totals / Makers     | Halves and team totals     | Makers |       5.8 |       5.6 |        4.4 |         1.2 |
| Halves and team totals / Takers     | Halves and team totals     | Takers |       6   |      -5.3 |       -4.2 |        -1.1 |
| Player props / Makers               | Player props               | Makers |      19.3 |       1.2 |        0.9 |         0.3 |
| Player props / Takers               | Player props               | Takers |      16.4 |      -1.4 |       -1   |        -0.4 |
| Tennis / Makers                     | Tennis                     | Makers |      43.8 |       1.7 |        0.7 |         1   |
| Tennis / Takers                     | Tennis                     | Takers |      44.5 |      -1.6 |       -0.7 |        -1   |
| Soccer, UFC, golf, esports / Makers | Soccer, UFC, golf, esports | Makers |       3.5 |       2.2 |        1.7 |         0.5 |
| Soccer, UFC, golf, esports / Takers | Soccer, UFC, golf, esports | Takers |       3.4 |      -2.3 |       -1.8 |        -0.5 |
| All / Makers                        | All                        | Makers |     260.1 |       1.3 |        0.8 |         0.5 |
| All / Takers                        | All                        | Takers |     259.5 |      -1.3 |       -0.8 |        -0.5 |
