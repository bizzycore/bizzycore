# Supplier Margin Protection

[Download the free offline diagnostic](./Supplier-margin-diagnostic.html?raw=true). Save the HTML file and open it in a current browser.

Compare previous and current XLSX, CSV, or TSV price lists for one supplier. Select the worksheet and header row, map the SKU and price columns, set a target margin, then download the exceptions as CSV. Optional projected annual volume lets you estimate annual gross profit exposure. Load the fictional example to see the calculation before using your own exports.

Use one row per SKU, the same price and unit basis, and costs and selling prices in the same currency for each row. Use plain decimal amounts. Excel formulas require saved values. Current limit is 20,000 rows per file. The browser keeps input in memory only. The page makes no network requests, and any exported CSV remains on your device.

## Which price increase costs more?

A $10 item going up 8% on 1,000 units adds **$800 a month**. A $10 item going up 20% on 50 units adds **$100**. Start with the first item if both selling prices stay fixed.

Use the free diagnostic above for two supplier files. If you already have old cost, new cost, selling price and monthly units together in one export, [see a sample monthly pricing worksheet](https://bizzycore-reviews.branchingkangaroo1.chatgpt.site/#margin). The separate [Margin Protection desktop tool ($99 once)](https://carpenterchris0.gumroad.com/l/ghlutm?utm_source=github&utm_medium=diagnostic_readme&utm_campaign=monthly_margin) ranks monthly changes and calculates target prices by SKU.

## Measure repricing delay

If you already changed the selling price after a supplier’s cost increase, map both effective dates in the current file. Enter the dates as YYYY-MM-DD text and include projected annual units. The report shows elapsed days and the estimated incremental cost during the delay. It assumes annual sales volume is spread evenly over the year. Keep this estimate separate from annual exposure for the same SKU.

Try the fictional example. One SKU costs $1 more per unit for 30 days before its selling price changes. At 1,800 projected units a year, the estimate is $147.95 for the delay. If either date or the volume is missing, the report leaves the dollar estimate blank.

## Evaluate weekly monitoring

BizzyCore is evaluating a $249/month supplier exception report. [Email BizzyCore about a pilot](mailto:bizzycore@gmail.com?subject=Supplier%20margin%20pilot&body=Approximate%20number%20of%20SKUs%3A%0ASupplier%20updates%20per%20month%3A%0AException%20you%20need%20to%20catch%3A%0A) with your approximate SKU count, how often costs change, and an example of the kind of exception you need to catch. Leave purchase costs, selling prices, customer records, and attachments out of email. You can use the free diagnostic without signing up.

## Continue a supplier pricing workflow

- **Update a spreadsheet each time a supplier sends new prices.** [Preview the prefilled Keep My Columns task](https://apify.com/bizzycore/keep-my-columns/examples/compare-supplier-price-lists-and-keep-negotiated-costs) before starting a run. In the example, SKU `007` shows a $1.25 supplier price increase while its $22.00 negotiated cost and buyer note carry forward. SKU `042` changes currency and gets no price delta. For your own approved exports, keep SKU identifiers as text and choose the columns you want to preserve. An Apify account is required to run the task. Each completed workbook costs $1.
- **Compare competing quotes for an order.** The [$49 Supplier Bid Comparison Toolkit](https://carpenterchris0.gumroad.com/l/supplier-bid-comparison?utm_source=github&utm_medium=diagnostic_readme&utm_campaign=supplier_margin_diagnostic&utm_content=bid_workbook) is a one-time Excel purchase for comparing vendor quotes and their landed costs.
