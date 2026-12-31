# Orders
Operators can export an order and inspect order count. Exclude billing.
Success requires one correct CSV row for order 7 and count 1 without export enabled.
The orders service owns Order. CLI reads orders locally. The second channel uses a mail adapter.

## Requirements
| ID | Source requirement |
| --- | --- |
| R1 | Export an order |
| R2 | Send the export |
| R3 | Show order count |
| R4 | Schedule exports |
| R5 | Bill operators |

## Contracts
S1 owns CSV-v1 (order ID, total, no header). S2 consumes CSV-v1.

## Regression and final acceptance
Pending. Record checks, revisions, evidence per slice, measure results and final verdict here.
