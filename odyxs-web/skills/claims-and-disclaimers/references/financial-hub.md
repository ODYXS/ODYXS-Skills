# Financial Hub claims

Copied from the code at commit `af5e89b`. All paths are in the Financial Hub repo. These are the current strings, not an approved standard: they differ from each other, which is what an audit reports.

## Disclaimer strings

| Text | Where |
|---|---|
| "AI-generated. Informational only. Not financial advice." | `ADVICE_DISCLAIMER` in `src/features/dashboard/riskAdviceMath.ts` (shown by `RiskAdvice.tsx`); `DISCLAIMER` in `functions/_lib/ask.ts` (sent by `/api/ask`, `/api/risk-advice`, `/api/stress-test`; shown by `src/features/buynext/StressCheck.tsx`) |
| "AI-generated, can be wrong." | `src/features/search/QuickJump.tsx` (Ask AI answers) |
| "Informational only. Not financial advice. This does not consider your goals, time horizon or other assets." | `src/features/dashboard/RiskCard.tsx` |
| "Informational only. Not financial advice." | `src/features/newsletter/EarningsView.tsx` (inside the help bubble); `functions/_lib/recommendations/screen.ts` (API field) |
| "For information only, not financial advice." | `src/features/stock/DeepDive.tsx` (two notes) |
| "Not financial advice." | `src/features/stock/Financials.tsx` (two notes), `src/features/stock/StockPanel.tsx` |
| "Informational, not financial advice." | `src/features/newsletter/MarketsView.tsx`, `src/features/newsletter/MarketPanel.tsx` |
| "Informational, not advice." | `src/features/dashboard/LookThrough.tsx`, `src/features/buynext/NextMoneyCard.tsx` |
| "Well-known stocks and funds, described by simple rules. Not ranked, not financial advice." | `src/features/dashboard/RecommendationsSection.tsx` |
| "Personal planning simulation for informational purposes, not financial advice." | `DISCLAIMER` in `src/features/plan/planMath.ts` (shown by `PlanTab.tsx`) |
| Brief bottom line, one per mode, all ending "Not financial advice." | `bottomLine` in `src/features/newsletter/briefMath.ts` |

Legal page: `src/features/legal/LegalPage.tsx` (section `informational`) and `src/features/legal/legalContent.ts`.

## Estimate wording

| Value | Wording and where |
|---|---|
| Expected growth | "Indicative model from past returns, company growth and sector benchmarks. Not a forecast or guarantee." and "Range: up to 10 points either side of each estimate, less for steadier tickers." (`src/features/dashboard/EvolutionCard.tsx`); per ticker "No estimate: N% assumed" (`src/features/dashboard/autoGrowth.ts`) |
| Other projections | " Assumptions, not a forecast." (`EvolutionCard.tsx`); "These are assumptions, not a forecast, and you can lose money." (`PlanTab.tsx`); "this is a reading of the price, not a forecast." (`DeepDive.tsx`) |
| Buy price read from a screenshot | "Estimated from ... P&L. Edit if needed." (`estimateNote` in `src/features/dashboard/screenshotMath.ts`) |
| Buy date read from a screenshot | "Estimated date: ... Edit if needed." (`dateNote`, same file) |

## Help bubbles
Limit: 2 per screen, configurable. Bubbles use the class `po-help` (`src/components/Popover.tsx`):
- `src/features/dashboard/Trace.tsx`, used in `RiskCard.tsx` ("Risk score").
- `PopoverHelp` in `src/features/newsletter/EarningsView.tsx`.
- `src/features/newsletter/AskPreview.tsx`, beside the Ask AI footer in `QuickJump.tsx`.

Count them on the rendered screen, with overlays open, not from this list.
