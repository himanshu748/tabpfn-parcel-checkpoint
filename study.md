# Does a late warning still help?

Twelve lanes and eight rounds with the same fault timeline. A tick lasts 0.1 simulated seconds. Only the availability of the signal is delayed. This fixed replay cannot measure how inspections might change later faults.

| Scenario | Lag (ticks) | Model hits | Rule hits | Extra checks on safe parcels | Extra hits |
|---|---|---|---|---|---|
| drift | 0 | 74 | 63 | 3 | 11 |
| drift | 8 | 69 | 55 | 3 | 14 |
| drift | 16 | 62 | 51 | 3 | 11 |
| drift | 32 | 51 | 39 | 2 | 12 |
| mixed | 0 | 82 | 78 | 0 | 4 |
| mixed | 8 | 75 | 74 | 0 | 1 |
| mixed | 16 | 70 | 66 | 0 | 4 |
| mixed | 32 | 58 | 54 | 0 | 4 |

[Try the interactive demo](https://himanshu748.github.io/tabpfn-workshop/inspection/) · [Reproduce the comparison](https://github.com/himanshu748/tabpfn-workshop/blob/main/STUDIES.md)
