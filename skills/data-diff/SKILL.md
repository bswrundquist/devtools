---
name: data-diff
description: Compare two datasets by key, verify coverage and distinguish differences from partial checks or verified equivalence.
---

# Compare datasets by key

## Define the comparison

Agree on the grain, business key, columns, filters, snapshot, time zone and tolerances. Use stable snapshots when either side can change. Check the schema and normalize only differences that the contract permits. Preserve distinctions such as null versus empty string unless the contract says otherwise.

For large inputs, estimate cost and inspect partition counts or summaries first. Use these to direct investigation. Summaries cannot establish equality. Swapping two amounts between customers preserves counts, key sets, null counts and column totals.

## Verify the key

Run the following check on **each** input after applying the same scope. For a composite key, group by all key columns and check each component for nulls.

```sql
SELECT id, COUNT(*) AS occurrences
FROM table_a
GROUP BY id
HAVING id IS NULL OR COUNT(*) > 1;
```

If either side has a missing or duplicate key, report that before joining. Resolve the grain or compare complete rows with their multiplicities when that is the agreed contract. A many-to-many join can invent changes or hide them.

## Verify membership and values

For the example contract `(id, amount, status)`, use one full comparison over the requested scope. Adapt the join and null-safe comparison to the dialect. Include every promised value column and key component.

```sql
SELECT
  COUNT(CASE WHEN b.id IS NULL THEN 1 END) AS only_in_a,
  COUNT(CASE WHEN a.id IS NULL THEN 1 END) AS only_in_b,
  COUNT(CASE WHEN a.id IS NOT NULL AND b.id IS NOT NULL AND
    (a.amount IS DISTINCT FROM b.amount OR a.status IS DISTINCT FROM b.status)
    THEN 1 END) AS changed_rows
FROM table_a AS a
FULL OUTER JOIN table_b AS b ON a.id = b.id;
```

Compare nulls explicitly before applying numeric tolerances. For nested values, decide whether ordering is significant. Use a bounded, redacted sample of mismatches for diagnosis after counting the entire scope. For partitioned comparisons, account for keys moving between partitions.

## Report

Give the snapshot and filters, schema and key checks, rows on each side, missing keys in each direction, changed rows and affected columns. Distinguish evidence from suspected causes.

- **Different** when you find a counterexample. Say if the count is a lower bound.
- **Equivalent within scope** only after the complete agreed comparison passes, including all keys, columns and partitions.
- **Partial or inconclusive** if only samples or summaries were checked, keys are unresolved or the budget prevented full verification. State what remains.
