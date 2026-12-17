# Supplier price alerts and stockout routing for n8n and Make

A supplier changes a price and switches currencies in the same export. A simple price alert sends a buyer the wrong comparison. This workflow sends that case to review first. It routes counts only, without forwarding item rows, names or negotiated prices.

## Run the synthetic demo

Download [the workflow JSON](n8n-stock-alerts.json). Inspect the two JavaScript nodes and import the file into an empty n8n workflow with Code nodes enabled. Leave scheduling off. Execute manually and inspect **Route counts only**. The demo makes no API requests, sends no messages and needs no credentials. Your automation provider’s execution allowance still applies.

For a local check, save [routing-demo.js](routing-demo.js) beside the unchanged JSON and run `node routing-demo.js` with a current Node.js runtime. Use only reviewed files. The test executes the embedded code. It checks the connections, rejects missing and negative counts and verifies that a private note is dropped. Tested locally with a mock n8n input. Native gallery review and hosted import have not been verified.

| Synthetic input | First matching route | Suggested action |
|---|---|---|
| Price increase with currency change | review | Check currency and units before comparing |
| Stockout and price increase | purchasing | Review affected SKUs in the private workbook |
| Restock alone | replenishment | Recheck backorders |
| No watched exceptions | archive | Record completion without notifying anyone |

## Make scenario recipe

Use JSON > Parse JSON with one synthetic object from the sample node. Add a Router. Require nonnegative integer counts for matched, added, reviewRows, protectedConflicts, stockouts, restocks, increases and currencyChanges. Stop on missing fields. Make can run multiple branches, so use mutually exclusive filters.

1. Review if reviewRows, protectedConflicts or currencyChanges is positive.
2. Purchasing if all three review counts are zero and either stockouts or increases is positive.
3. Replenishment if those five counts are zero and restocks is positive.
4. Archive if all six alert counts are zero.

Test each case without a live destination. In n8n, use a Switch on route instead. Never create purchase orders from counts.

## Optional recurring comparison

We maintain [Keep My Columns on Apify](https://apify.com/bizzycore/keep-my-columns?utm_source=github&utm_medium=workflow&utm_campaign=supplier_alerts). The demo is free and works independently. The optional Actor is priced at $1 per completed workbook. Confirm pricing, platform allowances and storage costs before enabling runs. Try the [supplier price input](https://apify.com/bizzycore/keep-my-columns/examples/compare-supplier-price-lists-and-keep-negotiated-costs) or [stockout input](https://apify.com/bizzycore/keep-my-columns/examples/detect-stockouts-and-restocks-from-two-inventory-snapshots) to inspect the schema.

Keep the approved baseline privately. Compare only new snapshots using stable keys and catalog alerts. Skip unchanged inputs. Use a customer-controlled schedule, scoped credentials in the platform secret store, a per-run cap and a monthly stop limit. Persist the run ID and poll it after interruption. Never resubmit an uncertain start. On success fetch the run’s OUTPUT record, deduplicate by run ID and pass only the eight validated counts to this router. Hold the baseline for review on exceptions. Limit execution logs and set deletion dates for snapshots, workbooks and run history separately. Disable the trigger to stop future runs.
