# Fee snapshot, 18 December 2026

Ex-VAT unless stated. **VERIFIED** means read on the provider's own page on this date. **NOT VERIFIED** means the page blocked automated reads (HTTP 403) or did not publish the figure, so the number comes from search results. Re-verify everything before quoting it to a client.

| Provider | Rate | Status | Source / note |
|---|---|---|---|
| Yoco Core (in person) | R0/mo, 2.30% debit and credit to R50k/month; debit 1.35% in R50k-R200k band | VERIFIED | yoco.com/za/pricing. No R49 machine fee appears on this page (earlier search results claimed one). Standard payouts free (1-2 business days), fast payouts 0.75% (min R7.50), instant 1.50% (min R15). Handheld machine from R699. |
| Yoco Pro | R499/mo, 1.95% debit, 2.15% credit to R50k | VERIFIED | Not worth it at small turnover. |
| Yoco online / payment link | 2.95% + R2.00 (Core, to R50k) | VERIFIED | Payment links are listed as included. A once-off signup fee applies if you do not own a Yoco machine; its amount is not on the page. |
| Capitec Business machine | 1.85% headline, tiered by monthly sales | NOT VERIFIED | Capitec pages return 403. Search results: Pro R699, Print R1,399, account R50/month. Under-R50k debit vs credit split unconfirmed. |
| PayFast | card 3.2% + R2, EFT / Capitec Pay 2% min R2, Zapper / SnapScan 3.5% + R2 | NOT VERIFIED | payfast.io returns 403. Search results only. |
| Ozow | Capitec Pay, pay by bank, PayShap Request 1.5% (min R1.00); cards 2.85% (min R1.00); payouts and instant refunds R3; WhatsApp payment-request message R0.35 each | VERIFIED | ozow.com/pricing. No setup or monthly fee, next-day settlement. VAT treatment not stated on the page. No ERPNext app found. |
| Stitch Express | Capitec Pay 2%, local cards 2.95%, international 3.4%, Pay Later 5.7%; payouts R2 standard, R10 instant; refunds free; custom pricing over R200k/month | VERIFIED | stitch.money/express. Support pages (403) reportedly say 1.9% and R2.30 payouts. Verification takes up to 1 business day. |
| Paystack | card 2.9% + R1, EFT / Capitec Pay 2% | NOT VERIFIED | paystack.com pricing returns 403. Its support article confirms EFT (via Ozow) and Capitec Pay exist for ZA, need extra KYC, once-off payments only, R0.01-R100k per transaction. |
| Peach Growth plan | cards 2.95% + R1.50; Capitec Pay and pay by bank 1.50% + R1.50; no setup or monthly fee | VERIFIED | peachpayments.com/fees. Tokenisation R200/month if used. The earlier claim of R300-R499/month was wrong for the Growth plan. |
| SnapScan | starts 2.95%, falls with previous month's turnover | VERIFIED | snapscan.co.za/merchant |
| Zapper | no fee published on its site | UNVERIFIED | Ask Zapper sales. |
| iKhokha | 2.75% to R40k, R2.50 per settlement | NOT VERIFIED | Search results only. |

## Facts established, 18 Dec 2026

- **Card surcharging:** search results say South African merchants may not add a card surcharge (Consumer Protection Act section 23 per the Ombudsman, plus Visa, Mastercard and PASA rules). A cost built into the displayed price is the reported exception.
- **VAT:** search results from SARS pages say the compulsory registration threshold rose from R1m to R2.3m and the voluntary threshold from R50k to R120k with effect from 1 April 2026. Several SARS pages still show the old figures. Confirm on SARS.
- **WhatsApp (Meta pricing page):** Meta charges per delivered business-initiated message since 1 July 2025 and does not charge for user-to-business messages. Messages inside an open 24-hour customer-service window sent as non-template are service messages with a monthly free tier. South African utility and authentication rates rose on 1 October 2026; the rate card is a CSV not readable in the page. Meta's payments documentation lists India and Brazil sections only, with no South Africa section.
- **ECTA section 44:** seven-day cooling-off for distance sales. Whether it covers appointment bookings is NOT VERIFIED; the section 42(2) text was not read.
- **ERPNext:** the built-in Appointment doctype (CRM module, read from GitHub source) has customer, scheduled time, status and calendar fields only, with no payment or deposit fields. Appointment Booking Settings cover slots, agents, holidays, duration and portal.
- **Frappe Paystack app** (github.com/mymi14s/frappe_paystack, MIT, 36 installs, v15 and v16, latest commit 12 Aug 2026): ZAR is in SUPPORTED_CURRENCIES; the webhook verifies an HMAC-SHA512 signature with a constant-time compare, rejects invalid signatures, optionally restricts source IPs, rate-limits, checks the captured amount against the Payment Request and skips requests already Paid. Payment links for Sales Invoice, Sales Order and POS Invoice, partial payments and expiring links are described on its listing. Read once; not run.

Not covered: FNB, Standard Bank, Absa and Nedbank merchant machines, PayShap fees outside Ozow, Capitec Pay fees paid by gateways.

## Reference case (the Nail Boutique baseline)

168 hrs, 80% booked, 80% nails, 54 clients at R400 for 2 hrs, 54 quick jobs at R40 for 15 min. Revenue R23,760/month, 108 transactions, 121.5 hrs used, 46.5 unsold, 72.3% utilisation. Yoco Core in person R546.48/month, Capitec machine R439.56 (unverified), PayFast card R976.32 (unverified).
