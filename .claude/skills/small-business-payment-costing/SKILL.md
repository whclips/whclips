---
name: small-business-payment-costing
description: Choose and cost digital payment options (card machines, payment gateways, QR, instant EFT) for a small South African service business, such as a salon, studio or clinic, and build the costing workbook. Use whenever the user asks which payment provider fits a small business, wants PayFast, Yoco, Peach, Zapper, Ozow, Capitec, iKhokha, Paystack or Stitch compared, asks how to maximise what the owner keeps after payment fees, or wants a capacity/revenue baseline with payment costs and a no-show deposit analysis, even if they never say "workbook" or "skill".
---

# Small-business payment costing (South Africa)

The goal is the owner's net take-home, not the lowest headline rate. For a small business, fees are roughly 2-3% of revenue, so the comparison must also cover the other things that move net income: fixed per-transaction fees on small tickets, monthly fees, VAT, and no-shows.

## Working with this user

- State today's date at the start. Fee pages change, so every figure you quote needs a date.
- Lead with the answer, then the reasoning. Say plainly when a source is weak or sources conflict, and label each fee High / Medium / Low / Unverified.
- Before adding any new tool, check whether something already in use covers the need, for example the owner's booking system or accounting package.
- The user is learning to code. Give the steps to build the model by hand first. Only build it yourself when they ask, as they did when this skill was written.
- When a piece of work looks repeatable, say it could become a skill.

## Workflow

1. **Capture the baseline.** Collect hours per month, booked %, share of booked time per service, service length, price, and clients per month for each service line. Recompute the arithmetic yourself. Quick jobs often do not fill the hours they were given, and unsold hours are worth reporting separately because they are often a bigger lever than fees.
2. **Check what exists.** Ask what booking or POS system the owner uses and which bank. Many booking tools take payments, and bank-linked machine rates (Capitec, Nedbank-linked iKhokha) depend on where the owner banks.
3. **Verify fees on the provider's own page.** Search snippets disagree with each other, so read the page: `curl -sL -A 'Mozilla/5.0'` through the session proxy, then strip the HTML to text. The web-fetch agent cannot resolve these hosts. Some sites (Capitec, PayFast, Paystack pricing) return 403 to automated clients; do not work around that, mark those figures NOT VERIFIED and ask the owner for a written quote instead. The session's network allowlist may need the provider hosts added. Read `references/fee-snapshot.md` for the last-known figures and the lessons already learned, but treat them as stale. Record conflicts instead of picking silently, and never quote a figure you could not find.
4. **Cost it per transaction first.** Compute the fee on each ticket size, because fixed fees such as R2 are 5% of a R40 sale. Then total per month, then add VAT treatment: provider rates are ex-VAT, and an owner who is not VAT-registered cannot reclaim the 15%.
5. **Model no-shows.** A deposit that cuts no-shows usually outweighs the whole difference between providers. Use placeholder rates, mark them as placeholders, and ask for the owner's real numbers.
6. **Build the workbook** with `scripts/build_model.py <output.xlsx>`. Edit the input constants and the provider table at the top of the script to match the client, then run the recalc script from the xlsx skill and confirm there are zero errors. The tabs are Baseline, Fees (provider table plus scenarios), NoShow and Notes.
7. **Check against known totals** before delivering: revenue, hours used plus unsold equals hours available, and each scenario against a hand calculation of one provider.
8. **Report** the shortlist, the open items (VAT status, real no-show rate, written quotes), and what you did not cover.

## Output

A short answer first (recommended stack and why), then a table of cost per ticket size and per month, then the open items. Mark unverified figures where they appear, not in a footnote.

## Pitfalls already seen

- QR wallets are not automatically cheaper. Through PayFast, Zapper and SnapScan cost more than cards.
- Gateways with a monthly fee (Peach) lose at small turnover.
- A bank-linked rate found in one third-party source is not a quote. Ask for the commission schedule in writing.
- Deposit refunds: whether the provider returns its fee is unverified. Check before writing a refund policy.
