# Financial Hub data

Copied from the code at commit `af5e89b`. All paths are in the Financial Hub repo. Re-read the code before relying on a value.

## Endpoints (`functions/entry.ts`, `ROUTES`)

| Method | Endpoint | Data | Cache |
|---|---|---|---|
| GET | `/api/quotes?symbols=` | Quotes, `{ quotes, errors }` | 60 s |
| GET | `/api/fx?base=` | Rates for the currencies in `functions/_lib/currencies.ts` | 6 h |
| GET, POST | `/api/brief` | Daily Brief (GET), publish (POST) | GET is `no-store` in the browser |
| GET | `/api/markets/overview` | Indices, gauges, sector ETFs, movers | figures 300 s, movers 600 s |
| GET | `/api/markets/detail?symbol=` | One market | bars 300 s |
| GET | `/api/markets/chart?symbol=&range=` | One series | 1d 60 s, 1w 600 s, else bars 300 s |
| GET | `/api/earnings` | Earnings calendar | 6 h per (from, to); browser 300 s |
| GET | `/api/stock?symbol=` | Stock figures | price 60 s, year 6 h, fundamentals 24 h |
| GET | `/api/stock/[symbol]/financials` | Accounts and ratios | see the handler |
| GET | `/api/stock/[symbol]/deep-dive` | Deep dive | price 60 s; sources 6 h; browser 300 s when a source failed |
| GET | `/api/portfolio/expected-growth?tickers=` | Indicative yearly rate, at most 8 tickers | 24 h per ticker; an incomplete estimate is not kept |
| POST | `/api/positions/parse-screenshot` | Positions read from an image | never |

Also: `/api/digest`, `/api/history`, `/api/intraday`, `/api/names`, `/api/profiles`, `/api/recommendations`, `/api/search`, `/api/health` (GET); `/api/ask`, `/api/risk-advice`, `/api/stress-test` (POST).

## Fallback order

| Feed | Order | Where | When all fail |
|---|---|---|---|
| US quotes | Finnhub, then Yahoo | `functions/_lib/chain.ts` | symbol goes to `errors` |
| EU quotes | Twelve Data, then Yahoo, then Stooq | `functions/_lib/chain.ts` | symbol goes to `errors` |
| FX | Frankfurter only | `functions/api/fx.ts` | 502, also on an incomplete set |
| Earnings | Finnhub only | `functions/api/earnings.ts` | 502; without a key 200 with `status: "unconfigured"` |
| Ask AI and other AI text | Gemini, then Groq | `functions/_lib/ask.ts` | endpoint error |
| Screenshot reading | Gemini only | `functions/api/positions/parse-screenshot.ts` | 502 |

A provider only gets the symbols the previous one did not answer.

Timeouts: quote providers use `functions/_lib/backoff.ts` (4 s per attempt, one retry after 250 to 500 ms); feeds 5 s (`providers/digestutil.ts`); markets batches 6 s (`_lib/markets.ts`); brief AI 20 s per provider; screenshot 30 s.

## Cache lifetimes (`TTL` in `functions/_lib/cache.ts`, seconds)

| Key | Seconds |
|---|---|
| `quotes` | 60 |
| `fx` | 21600 |
| `basicFinancials` | 86400 |
| `news` | 900 |
| `earnings` | 21600 |
| `recommendations` | 21600 |
| `digest` | 1800 |
| `history` | 21600 |
| `search` | 3600 |
| `names` | 604800 |
| `profiles` | 2592000 |
| `stockPrice` | 60 |
| `stockYear` | 21600 |
| `intraday1d` | 60 |
| `intraday1w` | 600 |

`cached()` keeps an in-memory layer per isolate (500 entries). KV (`MARKET_CACHE`) is used only for lifetimes of 900 s or more. A thrown error is not cached.

`MARKET_CACHE` is commented out in `wrangler.toml` (`[[kv_namespaces]]` block). While it is: caches are per isolate, the shared brief uses the Cache API plus memory, and the bot's own publishing door answers 503.

## Daily Brief

| `mode` | What it is |
|---|---|
| `editorial` | The bot's brief, formatted by AI (`formatter`: `gemini` or `groq`) |
| `direct` | The bot's text as written: formatting failed, no AI key, or no `formatted` column |
| `ai` | RSS fallback rewritten by AI |
| `rules` | RSS fallback in the publishers' own words |

Order in `functions/api/brief.ts`: newest bot brief of the last 24 h (`WINDOW_HOURS`); else the RSS brief; when that has no story or fails, the newest bot brief of the last 96 h (`KEPT_HOURS`) under its own date; 502 only when there is none.

RSS brief: stored 3.25 h (`BRIEF_TTL`); a `rules` brief is rebuilt after 30 min. A brief from the bot's own door is kept in KV for 96 h.

Cron: `0 */3 * * *` (`wrangler.toml`), handled by `scheduled` in `functions/entry.ts`. One log line per run (`cron: ok` or `cron: failed`). It makes no AI call for the RSS brief while a bot brief is up.

## Screenshot import
- Signed-in users only, same origin; PNG, JPEG or WebP, at most 8 MB, checked by the first bytes.
- 3 a minute and 12 an hour per IP, 8 an hour per user.
- The image is held in memory for one request, sent to Gemini only, never stored, cached or logged.
- Only the ticker goes to price sources. A value not shown is `null`; unsure fields are listed in `check`.
- A buy price not printed is derived in `functions/_lib/derivePrice.ts`, a buy date in `functions/_lib/buyDate.ts`. Both are labelled as estimates in the UI (`src/features/dashboard/screenshotMath.ts`).

## Fixtures and tests
- Saved provider answers and feeds: `tests/fixtures/`.
- Tests: `tests/functions-chain.test.ts`, `tests/functions-brief.test.ts`, `tests/functions-bot-brief.test.ts`, `tests/functions-markets.test.ts`, `tests/functions-screenshot.test.ts`, `tests/functions-expected-growth.test.ts`.
- `tests/fixtures/` holds no screenshot images with expected answers, so AI extraction accuracy has no fixture set yet. The screenshot endpoint is tested against mocks only.
