# Compare two supplier spreadsheets and route price and stock exceptions

## Compare supplier price lists by SKU in Excel

When a new supplier list arrives, review what changed and keep the buyer notes and negotiated costs from your last approved file. In this fictional example, SKU `007` has a $1.25 supplier price increase while its $22.00 negotiated cost stays in the workbook. A separate currency change is flagged for review.

[Preview the prefilled Keep My Columns example on Apify](https://is.gd/oVTPph) to inspect the inputs before you run anything. Keep your SKU column as text to preserve leading zeros. Previewing needs no account. Using your own files requires an Apify account and costs **$1 per completed workbook**.

## Try three free examples

**See the dollar impact before repricing.** Use the [free offline supplier margin diagnostic](../../tools/supplier-margin) to compare two XLSX or CSV snapshots, estimate annual gross profit exposure from your projected unit volume, and download the SKUs that need review. In the fictional example, an $8 increase across 1,500 projected annual units puts $12,000 of gross profit at risk at an unchanged selling price. The diagnostic page also points to the existing $49 toolkit for comparing replacement quotes and the proposed $249/month monitoring pilot for repeat cost updates.

[Open the live supplier comparison](https://sites.google.com/view/bizzycore-buyer-tools/compare-supplier-price-lists?utm_source=github&utm_medium=workflow&utm_campaign=buyer_tools), or use the [wholesale margin](https://sites.google.com/view/bizzycore-buyer-tools/wholesale-profit-margin-calculator?utm_source=github&utm_medium=workflow&utm_campaign=buyer_tools) and [reorder point](https://sites.google.com/view/bizzycore-buyer-tools/inventory-reorder-point-calculator?utm_source=github&utm_medium=workflow&utm_campaign=buyer_tools) calculators in your browser. Enter sample values immediately or compare two local CSV files without uploading them. For a scheduled n8n feed, [preview the sample exception report](#free-daily-supplier-intelligence-preview) before importing the workflow.


To use the interactive demo offline, right-click [this HTML file](https://raw.githubusercontent.com/bizzycore/bizzycore/main/workflows/supplier-alerts/working-examples.html), choose **Save link as**, and open the saved file in a browser. The inputs are synthetic. Both calculators and the CSV download run on your device without an account or upload.

| Try it | What to check |
|---|---|
| Supplier discrepancy report | A supplier quote rises from $24.50 to $25.75 while the negotiated cost stays $22.00. Download the three-row exception CSV from the demo, or inspect the before-and-after files below. |
| Wholesale quote contribution | A $24,000 example order yields $2,711.77 when financing landed goods for 70 days at 12%. The paid example also finances $670 in freight and order costs. That adds $15.42 in interest and leaves $2,696.35 in contribution. |
| Minimum order and case rounding | Demand for 290 units, a 500-unit minimum and a 24-unit case result in an order for 504 units. |

[Keep My Columns](https://apify.com/bizzycore/keep-my-columns?utm_source=github&utm_medium=public_demo&utm_campaign=supplier_decisions&utm_content=readme_actor) · [Supplier Bid Comparison Toolkit](https://carpenterchris0.gumroad.com/l/supplier-bid-comparison?utm_source=github&utm_medium=public_demo&utm_campaign=supplier_decisions&utm_content=readme_bid) · [Wholesale Deal Calculator](https://carpenterchris0.gumroad.com/l/wholesale-deal-calculator?utm_source=github&utm_medium=public_demo&utm_campaign=supplier_decisions&utm_content=readme_margin) · [Inventory Reorder and MOQ Planner](https://carpenterchris0.gumroad.com/l/inventory-reorder-moq?utm_source=github&utm_medium=public_demo&utm_campaign=supplier_decisions&utm_content=readme_reorder)

## Which comparison should I use?

**Compare two suppliers before approving an order.** Open the [free vendor quote calculator](https://sites.google.com/view/bizzycore-buyer-tools/compare-vendor-quotes?utm_source=github&utm_medium=workflow&utm_campaign=stockout_to_bid_comparison&utm_content=quote_calculator) to check minimum quantities, case sizes, freight, and lead times. In the sample, the $11.20 quote requires 600 units and arrives after the 10-day deadline. The $12.35 quote covers the 300 units needed, costs $3,785 with freight, and arrives in seven days. If the purchase calls for three bids, payment timing, or a saved Excel comparison, use the separate [Supplier Bid Comparison Toolkit ($49)](https://carpenterchris0.gumroad.com/l/supplier-bid-comparison?utm_source=github&utm_medium=workflow&utm_campaign=stockout_to_bid_comparison&utm_content=three_bid_workbook).

### Three quotes for one order

The paid Excel workbook compares three manually entered quotes for the same requirement. In this synthetic example, a buyer needs 1,200 units by day 21. All days are measured from the purchase order.

| Offer | Quoted unit price | Units ordered | Landed cash | Payment due | Arrival |
|---|---:|---:|---:|---:|---:|
| A | $12.35 | 1,200 | $14,748.60 | Day 30 | Day 14 |
| B | $12.00 | 1,200 | $15,006.72 | Day 10 | Day 18 |
| C | $11.20 | 1,500 | $18,330.00 | Day 0 | Day 32 |

Offer C has the lowest quoted unit price. Its minimum order adds 300 units, and it requires $3,581.40 more landed cash than Offer A on earlier payment terms. The workbook shows estimated financing, delay costs, and potential recovery on excess stock separately from landed cash.

**Compare bids, plan replenishment, and price a wholesale order.** If you need all three toolkits, the [Complete Business Toolkit Bundle ($99)](https://carpenterchris0.gumroad.com/l/complete-business-toolkit?utm_source=github&utm_medium=workflow&utm_campaign=supplier_decisions&utm_content=three_tool_bundle) includes them. The three separate purchases total $127 ($49 + $39 + $39). Each toolkit has its own offline calculator and Excel workbook.

**Compare two versions of the same supplier catalog.** Start with the free n8n workflow to see which prices and availability changed. It runs where you host n8n. There is no Apify request. Hosting or execution limits may apply.

**Use [Keep My Columns on Apify](https://apify.com/bizzycore/keep-my-columns?utm_source=github&utm_medium=workflow&utm_campaign=workbook_example)** when a buyer needs an updated Excel file with manual decisions preserved. The listed charge is **$1 per completed workbook**, independent of row count within the Actor limits. Check your platform and storage terms before running. No subscription is required by this example.

**Before opening Apify’s input page.** Check the [completed example workbook](apify-synthetic.xlsx) for the Master, Review, and Changes sheets. For a file upload, have a prior and current export ready as values-only, single-sheet XLSX or UTF-8 CSV, up to 4 MB each. The Input form has separate uploads for the two files. Replace the sample row arrays with `[]`, enter your exact matching and protected column names, and check the $1 completed-workbook price before starting. For inputs with the columns shown in the sample workbook, match on `store` and `sku` and protect `note`.

### Keep recurring prices separate by vendor

When several vendors quote the same item, keep one row per `vendorId` and `itemId`. In Keep My Columns, match on both fields. Preserve buyer-entered fields such as `vendorTaxRate`, `markupRate`, and `buyerNote` as protected columns. Use text IDs so an item like `001` keeps its leading zeros. Review duplicates before using the refreshed Master sheet.

In this fictional example, both rows are for item `001`. The reconciler brings in the new quoted costs and preserves the protected fields. A formula in your spreadsheet applies the approved rates.

| Vendor | New quoted cost | Example tax rate | Example markup | Example proposed price |
| --- | ---: | ---: | ---: | ---: |
| North | $10.50 | 5% | 20% | $13.23 |
| South | $10.10 | 8% | 20% | $13.09 |

The example rounds `cost × (1 + tax rate) × (1 + markup rate)` to cents. Keep your accounting system’s current price and last-updated date in its item export. Look those up by item ID after reconciling the vendor rows.

| Task | Free SKU workflow | Keep My Columns |
|---|---|---|
| Match records | One unique SKU | One or more identifiers, such as store plus SKU |
| Input | Two arrays in n8n | Structured rows or supported CSV and XLSX uploads in Apify |
| Buyer-maintained fields | Exception output only | Preserve selected fields on matching records |
| Audit | Change events and route | Excel Master, Review and Changes tabs for the comparison |

[Inspect a completed Excel example](apify-synthetic.xlsx) without an account. In **Master**, CA and US both carry SKU `001`. Each row keeps its own note while the quantities update from 2 to 9 and from 8 to 4. **Changes** records which value was used. **Review** has only its headers because both records matched on store and SKU. Save your approved workbooks if you need a longer audit history.

[See the supplier-price example above](#compare-supplier-price-lists-by-sku-in-excel) for a separate example that preserves negotiated costs and buyer notes. A second run can incur a second charge.

**Supply an explicit JSON body for API integrations.** If an integration shows a `helloWorld` placeholder, replace it with a complete input such as the synthetic example below. You can check the field names against the [current OpenAPI schema](https://api.apify.com/v2/actors/bizzycore~keep-my-columns/builds/default/openapi.json). Identifiers remain strings so their leading zeros survive.

```json
{
  "prior": [
    {"sku": "00041", "availableUnits": 12, "buyerNote": "Confirm next delivery"},
    {"sku": "00042", "availableUnits": 5, "buyerNote": "Retain until inventory clears"}
  ],
  "current": [
    {"sku": "00041", "availableUnits": 8},
    {"sku": "00043", "availableUnits": 20}
  ],
  "keys": ["sku"],
  "protected": ["buyerNote"]
}
```

A local run matched `00041`, kept its buyer note and updated its availability to eight units. It added `00043` and placed the missing `00042` in Review. Check the price and run settings before using the hosted Actor.

**Refresh a catalog when suppliers reuse part numbers.** If two suppliers both use part `012`, match on supplier plus part number and preserve the internal SKU separately. [Preview the existing vendor-catalog example](https://apify.com/bizzycore/keep-my-columns/examples/update-vendor-catalogs-and-preserve-internal-sku-mappings?utm_source=github&utm_medium=workflow&utm_campaign=catalog-refresh-vendor-sku). In the preview, match on `["vendor","part"]` and protect `["internalSKU"]`. The two suppliers’ part `012` keeps two distinct internal SKUs, new part `014` starts without a mapping, and a blank part number goes to Review. Previewing the inputs needs no sign-in. In a local synthetic test with 500 part numbers per supplier, the workbook matched 998 unambiguous records, added one new part without inheriting a mapping, and held five rows for review. Matching on part number alone produced zero matches. Start with an existing mapping. The Actor preserves it through a refresh. New mappings require buyer review. A completed hosted workbook costs $1.


**Compare the same catalog coverage each time.** If North sends a complete weekly export, use the North rows from the previous approved Master as the baseline. Keep other suppliers in their own snapshots. In a local test, comparing North’s file against a combined North and South baseline flagged an unchanged South item as removed. Matching the coverage left one genuine North removal for review and carried forward the buyer note on the matched item. When a supplier sends only changed rows, apply them to a copy of its prior full export and reconcile the resulting full snapshot. Check any explicit deletion notices separately. An omitted row in a change file gives you no evidence that the item was discontinued.

**When an item disappears and later returns.** The workbook puts a missing item and its buyer note in **Review**. If you use only that run’s **Master** as the next baseline, a returning item has no prior row to match. In a local test with two suppliers using part `012`, North’s returning row had a blank note while South kept its own. Save the prior approved workbook if you need that history. Verify the same supplier and part before restoring a note from it.

### Find a conflicting quote in the original records

Use the **Review** tab when the same supplier and SKU appear twice. In this synthetic example, North’s current export lists `00123` at $4.85 and $5.15. Both quotes and the prior $4.75 quote appear in **Review**. Look at **Snapshot** to choose the file and **Record** for its one-based data record. In a CSV with one header line and no multiline fields, current records 1 and 3 are file lines 2 and 4.

| Supplier SKU | Result |
|---|---|
| `00123` | Held out of **Master** until you resolve the conflicting supplier quotes. |
| `123` | Kept separate. Its quote updates to $9.25 and its buyer SKU `B-016` is preserved. |

Import or export identifiers as text so the leading zeros survive. Resolve the conflict against the supplier’s quote before using a price on a purchase order. This example was verified locally with synthetic inputs.

**Review incoming quotes before the next purchase order.** The synthetic workbook puts the latest $25.75 quote for `VALVE-007` alongside the protected $22.00 negotiated cost. Both values stay visible so the buyer can check the agreement before ordering. The workflow compares catalog files. Purchase receipts and FIFO cost layers stay in your inventory or accounting system.

## Quick start · free, no sign-in

1. Open [baseline.csv](baseline.csv) and [current.csv](current.csv). The supplier reordered three SKUs. Only the baseline holds buyer notes and negotiated costs.
2. Open the [Excel result for these snapshots](example.xlsx) and compare **Master** with **Catalog alerts**. VALVE-007 keeps its $22.00 negotiated cost even though the supplier now quotes $25.75. The [standalone CSV example](supplier-price-exceptions.csv) uses a separate browser fixture that shows how additions and missing SKUs are reported.
3. Use the [manual n8n demo](n8n-stock-alerts.json) below to try the four routing outcomes independently. No supplier file or token is required for that demo.

| SKU | Prior → current | Exception | Decision |
|---|---|---|---|
| VALVE-007 | $24.50 → $25.75 | 🟠 +$1.25 | Check the agreement |
| CAP-042 | Available → unavailable | 🔴 Stockout | Check an alternate source |
| GASKET-014 | Unavailable → available | 🟢 Restock | Review demand |

The example workbook was generated with a local test engine. The [comparison client](compare.py) uses your own Apify account for real comparisons. The manual n8n JSON only demonstrates routing. Neither hosted import nor end-to-end paid execution has been certified.

## Compare your files · optional paid run

Use a private macOS or Linux account with Python 3.10+, openpyxl 3.1.5 and trusted UTF-8 CSV exports. Download compare.py and both CSV files into one directory. Preserve identifiers as text. Use price as a positive or zero decimal with up to two fractional digits, currency as a three-letter uppercase code and available as true or false. Avoid sensitive information. Export only authorized columns. Both snapshots, including protected notes, are sent to Apify if you opt in.

Run these two local commands first. The first stores the baseline. The second stops at the authorization gate without uploading anything.

```sh
python3 compare.py vendor1 --seed baseline.csv
python3 compare.py vendor1 --current current.csv
```

For composite identifiers add `--keys supplier,sku` to both commands. Set `--protect contractCost,buyerNote` to your baseline headers. The defaults match the sample. Include the same options on each invocation. Protect only internal columns. The incoming values for these columns are ignored.

**Paid step** • Inspect the [Actor pricing](https://apify.com/bizzycore/keep-my-columns?utm_source=github&utm_medium=workflow&utm_campaign=supplier_alerts) first. Supply APIFY_TOKEN from your own secret manager with scoped Actor and result access. Never paste it into a template, shared file or terminal command. The client checks the effective pricing record for one $1 workbook event and stops if it finds additional platform usage charges. Only if you consent to an Actor charge of up to $1 for this changed comparison, run

```sh
python3 compare.py vendor1 --current current.csv --allow-paid --total-usd 1
```

The budget counts reserved starts across the lifetime of this local profile, including failed or uncertain starts. It never resets monthly. Other machines, profiles, provider costs and direct runs are separate. Keep one profile per feed and preserve its state. Do not remove the state to retry. The software blocks duplicate snapshots, concurrent starts and new starts inside 24 hours.

**Results** • A waiting response means run the same command with the identical file again to poll. The workbook lands in `~/.supplier-check/vendor1/report-RUNID.xlsx`. Route the JSON result by route, or send only its summary object to the n8n routing node. Deduplicate notifications by run ID. Review takes priority over purchasing, then replenishment. Successful clean results advance the baseline. A hold requires manual review. Stop automation and check the original run in Apify after any uncertain start, failed retrieval or price mismatch. Do not create a replacement run before reconciliation.

**Optional schedule** • Disabled by default. After your own validation, use a private scheduler with a fixed working directory, atomic CSV replacement and an explicit total cap. Never replace an input while waiting. Stop at hold or error. No outward alerts are preconfigured. Run `python3 compare.py vendor1 --cleanup` daily for inactive profiles. Reports age out after seven days and baseline rows after fourteen on the next invocation. Retained hashes and run IDs guard against duplicates. Set Apify retention separately. An expired baseline requires deliberate reconciliation and a fresh seed. No automatic reset or silent renewal.

**Troubleshooting** • Use unique, nonblank matching keys. Reject ambiguous rows before export. Use UTF-8 CSV, not native XLSX input for this client. A formula-like value is rejected, so export safe plain values. If the Actor configuration changes or access is denied, stop and inspect it instead of widening credentials.

[Supplier price example](https://apify.com/bizzycore/keep-my-columns/examples/compare-supplier-price-lists-and-keep-negotiated-costs) · [Stockouts](https://apify.com/bizzycore/keep-my-columns/examples/detect-stockouts-and-restocks-from-two-inventory-snapshots) · [Invoice lines](https://apify.com/bizzycore/keep-my-columns/examples/compare-purchase-order-lines-with-invoice-exports)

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


## Compare directly in n8n · free workflow

[Preview the four-row CSV](supplier-exception-tutorial-output.csv) to see what the workflow produces before importing it. BOLT goes to review because its currency changed. VALVE-007 goes to purchasing with a 125-cent increase, CAP-042 goes to purchasing for a stockout and GASKET-014 goes to replenishment after a restock.

[Download the annotated n8n workflow](supplier-exception-tutorial.json), import it into an empty workflow and leave it inactive. Run **Manual demo**, then open **Download supplier exceptions CSV** and select the binary file in its output. The CSV preview was generated by the unmodified workflow in local n8n 2.50.16 using its synthetic input. This workflow needs no credentials and makes no external requests.

[Download the SKU comparison JSON](supplier-monitor-n8n.json). This separate workflow compares two arrays inside n8n. Import into an empty workflow and execute manually. Replace the sample node with one input item containing prior and current arrays. Use unique sku strings, integer cents, three-letter currency and boolean available. No Apify account is needed for this version. It emits changed rows only and does not create a workbook. The sample yields two purchasing rows, one restock and one currency review. New and missing items go to review. The comparison code passed local tests. Hosted n8n execution is unverified.

## Check an invoice in Make

[Download the Make blueprint](invoice-make.json) and import it into an empty scenario. Leave scheduling off. The blueprint compares one invoice line with the corresponding purchase order line. Use whole units, integer cents, one currency and the same tax basis on both sides.

1. Open the first Tools module. Enter the purchase order line ID, ordered quantity, agreed unit cost, invoice line total and tolerance.
2. Select **Run once**, then open the last Tools module. Read `difference_cents` and `decision`. A positive difference means the invoice is higher. A negative difference means it is lower.
3. Check any **REVIEW** result against the source lines before posting the invoice. The blueprint uses Make credits and needs no credentials. It creates no orders or payments.

For the supplied 50 units at 1,250 cents, the expected total is **62,500 cents**. A 50-cent tolerance works like this.

| Invoice total | Signed difference | Result |
|---:|---:|---|
| 6,425¢ | −56,075¢ | REVIEW |
| 62,450¢ | −50¢ | WITHIN TOLERANCE |
| 62,550¢ | +50¢ | WITHIN TOLERANCE |
| 62,551¢ | +51¢ | REVIEW |

### Checking a full invoice export?

At 500 units, a $10.80 PO price and an $11.20 invoice price leave $200 to verify. Start with the free blueprint above for one line. For a full export, [preview the vendor questions and download a sample CSV](https://bizzycore-reviews.branchingkangaroo1.chatgpt.site/#invoice).

[Invoice Audit ($149 once)](https://carpenterchris0.gumroad.com/l/bsgtyx?utm_source=github&utm_medium=make_guide&utm_campaign=invoice_audit) matches two exports by PO and SKU. It separates repeated keys for manual review. Use one supplier and consistent units. It does not read PDFs or confirm what was received.

## Optional MCP access

Customers already using [Apify MCP](https://docs.apify.com/mcp) can limit Actor selection to `https://mcp.apify.com?tools=bizzycore/keep-my-columns`. Use your own authorized account. Inspect the schema before sharing any rows. Require a human decision for each billable call. The example client's local spending guard does not cover MCP or other independent runs. This configuration is optional and has not been live-tested.

## Use the exceptions in your next buying decision

- **Check a wholesale quote.** After a supplier raises prices, rerun landed cost, gross margin and cash tied up by payment terms before you accept the quote. The [Wholesale Deal Calculator ($39)](https://carpenterchris0.gumroad.com/l/wholesale-deal-calculator?utm_source=github&utm_medium=workflow&utm_campaign=supplier_cost_to_margin) is a separate Revenue Studio purchase.
- **Compare alternate suppliers.** After a stockout, compare quoted costs and terms across vendors before choosing a replacement. See the [Supplier Bid Comparison Toolkit ($49)](https://carpenterchris0.gumroad.com/l/supplier-bid-comparison?utm_source=github&utm_medium=workflow&utm_campaign=stockout_to_bid_comparison), also a separate Revenue Studio purchase.
- **Decide whether to reorder after a restock.** When GASKET-014 becomes available again, check demand, lead time and stock on hand in the [free reorder-point calculator](https://sites.google.com/view/bizzycore-buyer-tools/inventory-reorder-point-calculator?utm_source=github&utm_medium=workflow&utm_campaign=restock_to_reorder). For a saved Excel plan that also tracks inbound stock and supplier minimums, use the separate [Inventory Reorder and MOQ Planner ($39)](https://carpenterchris0.gumroad.com/l/inventory-reorder-moq?utm_source=github&utm_medium=workflow&utm_campaign=restock_to_reorder).

The free workflow remains available above. These workbooks are optional and have separate checkouts.

### Worked example · a late purchase order changes the reorder decision

A restock alert says GASKET-014 is available again. Before placing an order, check whether the 40 units already on order will arrive in time. With 12 units of daily demand, seven days of supplier lead time and 24 units of safety stock, the reorder point is **108 units**. Start with 112 units on hand and 18 committed.

| Confirmed inbound in time | Inventory position | Calculator result |
|---:|---:|---|
| 40 units | 134 units | Above reorder point |
| 0 units | 94 units | Review reorder now |

Enter those values in the [free reorder-point calculator](https://sites.google.com/view/bizzycore-buyer-tools/inventory-reorder-point-calculator?utm_source=github&utm_medium=workflow&utm_campaign=late_inbound_reorder&utm_content=free_calculator). A 14-unit gap below the threshold is a reason to review the order, not an order quantity. Check the updated delivery date and the supplier's minimum, case size and freight before committing. 

For a separate synthetic example, consider 12 units per day, 14 days of lead time, four safety days, a 14-day review interval and an inventory position of 190. The reorder point is 216 and the order-up-to level is 384, leaving an unrounded need of 194 units. A 240-unit supplier minimum and 24-unit cases require 10 cases. At $12 per unit plus $110 freight, the order costs **$2,990**, or **$190 over a $2,800 budget**. Use the [Inventory Reorder and MOQ Planner ($39)](https://carpenterchris0.gumroad.com/l/inventory-reorder-moq?utm_source=github&utm_medium=workflow&utm_campaign=late_inbound_reorder&utm_content=excel_planner) to compare up to three scenarios before approving an order.

### Worked example · a late customer payment squeezes purchasing cash

The supplier needs $13,000 in week 1. You start with $12,000 in cash, want to keep a $5,000 reserve and have $4,000 available on an undrawn credit line. A wholesale customer owes you $10,000. Keep the supplier payment in week 1 and compare receiving the customer's cash that week with receiving it one week later.

| Customer payment arrives | Week 1 credit drawn | Week 1 closing cash | Below the $5,000 reserve |
|---|---:|---:|---:|
| Week 1 | $0 | $9,000 | $0 |
| Week 2 | $4,000 | $3,000 | $2,000 |

The timing changes how much cash is available even though the order value stays the same. When the delayed payment arrives in week 2, this example repays the $4,000 draw and closes at $9,000. The figures exclude interest and assume no other receipts or payments. The [Working Capital & Cash Flow Simulator ($39)](https://carpenterchris0.gumroad.com/l/working-capital-cash-flow?utm_source=github&utm_medium=workflow&utm_campaign=supplier_payment_timing) lets you compare three 13-week scenarios using your own payments, receipt timing and credit line.

### Before you reorder after a promotion

Calculate the same SKU twice. Use recent full-price sales for the planning case and keep the promotion rate as a separate stress test. If the item was out of stock during the comparison period, check whether the lower sales reflect fewer units available to buy. [Wholesale Managers’ post‑promotion buying analysis](https://wholesalemanagers.com/news/us-cyber-week-hits-a-record-486bn-online-what-wholesalers-should-read-into-it/)

For this synthetic example, 179 on hand plus 35 confirmed inbound minus 14 committed gives an inventory position of 200 units. Both cases use a 14-day lead time and four days of safety stock.

| Demand assumption | Reorder point | Decision at 200 units |
|---|---:|---|
| Promotion pace of 15 units per day | 270 | Review reorder now |
| Regular pace of 8 units per day | 144 | Above reorder point |

In the [free calculator](https://sites.google.com/view/bizzycore-buyer-tools/inventory-reorder-point-calculator?utm_source=github&utm_medium=workflow&utm_campaign=restock_to_reorder), enter 60 safety units for the first case and 32 for the second. With a 14-day review interval, a 240-unit minimum, cases of 24, a $12 unit cost and $110 freight, the first case rounds up to 288 units and $3,566 in cash. The regular-demand case calls for no order today. The [Inventory Reorder and MOQ Planner ($39)](https://carpenterchris0.gumroad.com/l/inventory-reorder-moq?utm_source=github&utm_medium=workflow&utm_campaign=restock_to_reorder) compares both assumptions and flags the $566 gap against a $3,000 budget.

## Free daily supplier intelligence preview

[Open the eight-row synthetic report](supplier-intelligence-example.csv) to see the decisions the workflow surfaces. VALVE-007 rose $1.25 per unit and lost 3.21 margin points in the sample. SEAL-008 went to review because the quote changed from a unit to a case. This CSV came from the workflow's manual demo in n8n 2.50.16.

[Download the inactive workflow JSON](https://github.com/bizzycore/bizzycore/releases/download/supplier-intelligence-v1.0.0/supplier-intelligence-n8n.json) and import it into your n8n instance. Start with **Run synthetic catalog demo** and download the CSV from the final report node. It demonstrates a price increase, margin erosion, stockout, restock, a currency change, discontinued and missing items, and a new SKU. When a file has a duplicate SKU, the report names the first and repeated data records. Ambiguous headers and incomplete files go to review without replacing the prior baseline.

The demo also shows why quote units matter. SEAL-008 changes from $2.20 for one item to $26.40 for a 12-unit case. The CSV shows the old and new units per quote and leaves the unit-price and margin changes blank. For feeds with mixed pricing, map `costUnits` to the units-per-quote header. Leave it blank for feeds where the cost is consistently per item.

**Compare case quotes before switching suppliers.** For the same item, a $120 case of 24 costs $5.00 per unit and a $144 case of 30 costs $4.80. For 250 units, with minimums of 240 and 300 units and freight of $40 and $30, respectively, the first offer requires 264 units and $1,360. The second requires 300 units and $1,470. Both meet the 10-day deadline at seven and nine days. The lower unit quote ties up $110 more before tax or any recovery on surplus stock. Enter the two per-unit prices, each case size, and the other terms in the [free vendor quote calculator](https://sites.google.com/view/bizzycore-buyer-tools/compare-vendor-quotes?utm_source=github&utm_medium=workflow&utm_campaign=stockout_to_bid_comparison&utm_content=quote_calculator). For a saved three-way comparison that includes payment timing and surplus recovery, use the [Supplier Bid Comparison Toolkit ($49)](https://carpenterchris0.gumroad.com/l/supplier-bid-comparison?utm_campaign=supplier_case_quotes&utm_content=three_bid_workbook&utm_medium=workflow&utm_source=github).

**Test a partial supplier export.** In a copy of the inactive workflow, open **Load two sample files as rows**. In its final return statement, pass `currentRows: currentRows.slice(0, 2)` in place of the `currentRows` shorthand. Run **Run synthetic catalog demo** again. The comparison flags six of the eight prior SKUs as missing, reports `quarantined`, and produces a six-row review CSV. The example uses a 25% missing-SKU threshold and proposes no replacement baseline. For production, compare the source file with the supplier’s expected row count before accepting a large drop.

For a daily supplier feed, configure an authorized direct HTTPS CSV or XLSX, choose the column mapping, and set your thresholds. The first production run seeds a baseline. Later runs compare the last accepted snapshot, skip identical data, and build an exception CSV. Keep one workflow per supplier and keep runs serial. Email and Slack are off unless you supply credentials and enable the corresponding node.

The comparison code, retry and suppression conditions, and synthetic CSV/XLSX fixtures were validated locally. It has been submitted for n8n review. Hosted production execution remains to be verified on a configured n8n instance.

**Optional paid upgrade from BizzyCore.** [Keep My Columns](https://apify.com/bizzycore/keep-my-columns?utm_source=github&utm_medium=workflow&utm_campaign=supplier_intelligence&utm_content=keep_my_columns) produces a separate Excel workbook that preserves selected buyer-maintained columns on matching IDs. Apify lists it at $1 per completed workbook. The free workflow does not call Apify.

## For purchasing publishers and educators

If you publish a purchasing newsletter or run distributor training, [apply to the BizzyCore affiliate program](https://carpenterchris0.gumroad.com/affiliates). Include your publication or training site, who it serves, and how you would share the tool. Approved affiliates can earn a 40% commission through Gumroad on eligible sales of selected paid workbooks, including the Supplier Bid Comparison Toolkit. Disclose the commission next to any referral link.
