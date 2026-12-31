# Orders
Next action — request plan approval. No changes started.

## Slices
| Slice | Outcome | Requirements | Depends on | Repositories | Mode | Change ID | Status | Acceptance | Rollback | Contracts | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | Export order | R1 | - | orders, cli | normal | - | planned | Order 7 exports 7,12 | Disable export | CSV-v1 | - |
| S2 | Email export | R2 | S1 | mail | normal | - | blocked | Receive CSV | Disable mail | CSV-v1 | - |
| S3 | Inspect count | R3 | - | orders | simple | - | planned | Count equals 1 | Hide count | - | - |

## Dispositions
| ID | Decision | Reason |
| --- | --- | --- |
| R4 | deferred | Requires scheduler |
| R5 | rejected | Outside operator scope |
