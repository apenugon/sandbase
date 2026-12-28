# Yahoo Finance Financial Statements API: pricing, parameters and code examples

`yahoo-finance/financials` · data API · Yahoo Finance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yahoo-finance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Ffinancials#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve comprehensive balance sheet and cash flow statements for a specified ticker symbol. The endpoint returns reporting periods alongside detailed line items such as assets, debt, liabilities, and operating cash flows.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Ffinancials#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Ffinancials#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-finance/financials", "keyword": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-finance/financials', {'keyword': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yahoo-finance/financials", {
  "keyword": "AAPL"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "yahoo-finance/financials", sandbase.Params{
		"keyword": "AAPL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yahoo-finance/financials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Specifies a single Yahoo Finance ticker symbol (e.g., AAPL) with required exchange suffixes retained. It does not perform full-text company name searches. The history, financials, news, analyst, and options actions…  |

## Details

This endpoint provides detailed financial statements for publicly traded securities on Yahoo Finance. It delivers structured arrays for balance sheets and cash flows across multiple quarterly and annual reporting periods. Requests require a single stock ticker symbol with necessary exchange suffixes.

### Use cases

- Evaluate a company's liquidity and debt levels by inspecting balance sheet line items.
- Track quarterly operating, investing, and financing cash flows to monitor capital allocation.
- Calculate financial health metrics such as working capital and net tangible assets.
- Audit historical share counts and shareholder equity changes across distinct financial quarters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-finance/financials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies a single Yahoo Finance ticker symbol (e.g., AAPL) with required exchange suffixes retained. It does not perform full-text company name searches. The history, financials, news, analyst, and options actions process one ticker per request to retrieve historical market data, financial statements, news items, analyst coverage, or options chains. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "financials",
  "platform": "yahoo_finance",
  "results": {
    "balance_sheet": [
      {
        "accountsPayable": 82252000000,
        "accountsReceivable": 43817000000,
        "accumulatedDepreciation": -77851000000,
        "asOfDate": "2026-09-30",
        "availableForSaleSecurities": 80213000000,
        "capitalStock": 104815000000,
        "cashAndCashEquivalents": 36305000000,
        "cashCashEquivalentsAndShortTermInvestments": 56722000000,
        "cashEquivalents": 3619000000,
        "cashFinancial": 32686000000,
        "commercialPaper": 1997000000,
        "commonStock": 104815000000,
        "commonStockEquity": 112093000000,
        "currencyCode": "USD",
        "currentAccruedExpenses": 6994000000,
        "currentAssets": 173857000000,
        "currentDebt": 11903000000,
        "currentDebtAndCapitalLeaseObligation": 11903000000,
        "currentDeferredLiabilities": 9636000000,
        "currentDeferredRevenue": 9636000000,
        "currentLiabilities": 169915000000,
        "finishedGoods": 4094000000,
        "gainsLossesNotAffectingRetainedEarnings": -6422000000,
        "goodwillAndOtherIntangibleAssets": 20278000000,
        "grossPPE": 129935000000,
        "incomeTaxPayable": 5287000000,
        "inventory": 14541000000,
        "investedCapital": 192204000000,
        "investmentinFinancialAssets": 80213000000,
        "investmentsAndAdvances": 80213000000,
        "landAndImprovements": 29413000000,
        "leases": 16143000000,
        "longTermDebt": 68208000000,
        "longTermDebtAndCapitalLeaseObligation": 68208000000,
        "machineryFurnitureEquipment": 84379000000,
        "netDebt": 43806000000,
        "netPPE": 52084000000,
        "netTangibleAssets": 91815000000,
        "nonCurrentDeferredAssets": 20379000000,
        "nonCurrentDeferredTaxesAssets": 20379000000
      }
    ],
    "cash_flow": [
      {
        "asOfDate": "2026-09-30",
        "beginningCashPosition": 35934000000,
        "capitalExpenditure": -9041000000,
        "cashDividendsPaid": -15721000000,
        "cashFlowFromContinuingFinancingActivities": -127446000000,
        "cashFlowFromContinuingInvestingActivities": -17280000000,
        "cashFlowFromContinuingOperatingActivities": 145097000000,
        "changeInAccountPayable": 12171000000,
        "changeInInventory": -8905000000,
        "changeInOtherCurrentAssets": -21117000000,
        "changeInOtherCurrentLiabilities": 13703000000,
        "changeInPayable": 12171000000,
        "changeInPayablesAndAccruedExpense": 12171000000,
        "changeInReceivables": -10710000000,
        "changeInWorkingCapital": -14858000000,
        "changesInAccountReceivables": -3994000000,
        "changesInCash": 371000000,
        "commonStockDividendPaid": -15721000000,
        "commonStockPayments": -86390000000,
        "currencyCode": "USD",
        "depreciationAmortizationDepletion": 13423000000,
        "depreciationAndAmortization": 13423000000,
        "endCashPosition": 36305000000,
        "financingCashFlow": -127446000000,
        "freeCashFlow": 136056000000,
        "investingCashFlow": -17280000000,
        "issuanceOfDebt": 0,
        "longTermDebtIssuance": 0,
        "longTermDebtPayments": -12396000000,
        "netCommonStockIssuance": -86390000000,
        "netIncomeFromContinuingOperations": 132175000000,
        "netInvestmentPurchaseAndSale": -5850000000,
        "netIssuancePaymentsOfDebt": -18307000000,
        "netLongTermDebtIssuance": -12396000000,
        "netOtherFinancingCharges": -7028000000,
        "netOtherInvestingChanges": -2389000000,
        "netPPEPurchaseAndSale": -9041000000,
        "netShortTermDebtIssuance": -5911000000,
        "operatingCashFlow": 145097000000,
        "otherNonCashItems": 568000000
      }
    ],
    "income": [
      {
        "asOfDate": "2026-09-30",
        "costOfRevenue": 245232000000,
        "currencyCode": "USD",
        "dilutedNIAvailtoComStockholders": 132175000000,
        "eBIT": 158063000000,
        "grossProfit": 233602000000,
        "netIncome": 132175000000,
        "netIncomeCommonStockholders": 132175000000,
        "netIncomeContinuousOperations": 132175000000,
        "netIncomeFromContinuingAndDiscontinuedOperation": 132175000000,
        "netIncomeFromContinuingOperationNetMinorityInterest": 132175000000,
        "netIncomeIncludingNoncontrollingInterests": 132175000000,
        "normalizedEBITDA": 171486000000,
        "normalizedIncome": 132175000000,
        "operatingExpense": 75539000000,
        "operatingIncome": 158063000000,
        "operatingRevenue": 478834000000,
        "otherIncomeExpense": 1174000000,
        "otherNonOperatingIncomeExpenses": 1174000000,
        "periodType": "12M",
        "pretaxIncome": 159237000000,
        "reconciledCostOfRevenue": 245232000000,
        "reconciledDepreciation": 13423000000,
        "researchAndDevelopment": 45765000000,
        "sellingGeneralAndAdministration": 29774000000,
        "taxEffectOfUnusualItems": 0,
        "taxProvision": 27062000000,
        "taxRateForCalcs": 0.17,
        "totalExpenses": 320771000000,
        "totalOperatingIncomeAsReported": 158063000000
      }
    ],
    "platform": "yahoo_finance",
    "symbol": "AAPL"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Specifies the category of financial data returned by the system. |
| `platform` | Identifies the source platform for the financial records. |
| `results.balance_sheet[].asOfDate` | Indicates the statement ending date for the corresponding balance sheet entry. |
| `results.balance_sheet[].periodType` | Designates the reporting span of the entry, such as quarterly (3M) or annual (12M). |
| `results.balance_sheet[].totalAssets` | Total value of all current and non-current assets owned by the entity. |
| `results.balance_sheet[].stockholdersEquity` | Total net worth belonging to the company's equity holders. |
| `results.cash_flow[].cashFlowFromContinuingOperatingActivities` | Net cash generated or used by core operational activities during the period. |
| `results.cash_flow[].freeCashFlow` | Operating cash flow remaining after deducting capital expenditures. |
| `results.cash_flow[].endCashPosition` | Cash and cash equivalents held at the conclusion of the statement period. |

### Notes

- Requires a single valid ticker symbol in the 'keyword' field; company name searches are not supported.
- Exchange suffixes must be included for international tickers.
- Results contain both quarterly (3M) and twelve-month (12M) reporting intervals.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-finance/financials.json`](../../../catalog/models/yahoo-finance/financials.json) · Store page: https://www.sandbase.ai/model/yahoo-finance/financials
