# Index
| Case | Claim | Log |
|---|---|---|
| account_data_fields | fields | logs/run.log:2 |
| flags_bitmask | Flags | logs/run.log:3 |
| balance_present | Balance | logs/run.log:4 |
| sequence_monotonic | Sequence | logs/run.log:5 |
| owner_count | OwnerCount | logs/run.log:6 |
| previous_txn_id | PreviousTxnID | logs/run.log:7 |
ALL_CHECKS_PASSED logs/run.log:8 Rerun python3 check_account_info.py; sha256sum -c MANIFEST.sha256
