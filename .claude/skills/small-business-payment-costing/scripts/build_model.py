from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

wb = Workbook()
F = "Arial"
base = Font(name=F, size=10)
bold = Font(name=F, size=10, bold=True)
title = Font(name=F, size=14, bold=True)
blue = Font(name=F, size=10, color="0000FF")
green = Font(name=F, size=10, color="008000")
hdr_fill = PatternFill("solid", fgColor="D9E1F2")
yellow = PatternFill("solid", fgColor="FFFF00")
thin = Side(style="thin", color="999999")
box = Border(top=thin, bottom=thin, left=thin, right=thin)
R = '"R"#,##0.00;("R"#,##0.00);-'
R0 = '"R"#,##0;("R"#,##0);-'
PCT = '0.0%'
PCT2 = '0.00%'
HRS = '#,##0.00'

def put(ws, ref, val, font=base, fmt=None, fill=None, wrap=False):
    c = ws[ref]; c.value = val; c.font = font
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    if wrap: c.alignment = Alignment(wrap_text=True, vertical="top")
    return c

def header(ws, row, labels):
    for i, t in enumerate(labels):
        c = ws.cell(row=row, column=i+1, value=t)
        c.font = bold; c.fill = hdr_fill; c.border = box
        c.alignment = Alignment(wrap_text=True, vertical="center")

# ---------------- Baseline ----------------
ws = wb.active; ws.title = "Baseline"
put(ws, "A1", "The Nail Boutique - baseline capacity and revenue", title)
put(ws, "A2", "Blue = input you can change. Black = formula. Yellow = assumption to confirm with the owner.", base)
header(ws, 3, ["Input", "Value", "Note"])
inputs = [
 (4, "Hours available per month", 168, HRS, "User-specified baseline"),
 (5, "Booked share of hours", 0.8, PCT, "User-specified"),
 (6, "Nail share of booked hours", 0.8, PCT, "User-specified"),
 (7, "Nail appointment length (hrs)", 2, HRS, "User-specified"),
 (8, "Nail price (R)", 400, R, "User-specified"),
 (9, "Nail clients per month", 54, '#,##0', "User-specified (53.76 rounded up)"),
 (10, "Quick job length (minutes)", 15, '#,##0', "User-specified"),
 (11, "Quick job price (R)", 40, R, "User-specified"),
 (12, "Quick job clients per month", 54, '#,##0', "User-specified"),
]
for r, lab, v, fmt, note in inputs:
    put(ws, f"A{r}", lab); put(ws, f"B{r}", v, blue, fmt); put(ws, f"C{r}", note)

header(ws, 14, ["Calculation", "Value", "Note"])
calcs = [
 (15, "Booked hours", "=B4*B5", HRS, "Expect 134.40"),
 (16, "Hours available for nails", "=B15*B6", HRS, "Expect 107.52"),
 (17, "Hours available for other tasks", "=B15-B16", HRS, "Expect 26.88"),
 (18, "Nail hours used", "=B9*B7", HRS, "54 x 2 = 108, slightly over 107.52 (rounding)"),
 (19, "Quick job hours used", "=B12*B10/60", HRS, "Expect 13.50, not the full 26.88"),
 (20, "Total hours used", "=B18+B19", HRS, "Expect 121.50"),
 (21, "Unsold hours (of 168)", "=B4-B20", HRS, "Expect 46.50"),
 (22, "Actual utilisation", "=B20/B4", PCT, "Expect 72.3% (not the 80% target)"),
 (23, "Idle hours inside the booked block", "=B17-B19", HRS, "Expect 13.38"),
 (24, "Nail revenue per month", "=B9*B8", R0, "Expect R21,600"),
 (25, "Quick job revenue per month", "=B12*B11", R0, "Expect R2,160"),
 (26, "TOTAL gross revenue per month", "=B24+B25", R0, "Expect R23,760"),
 (27, "Transactions per month", "=B9+B12", '#,##0', "Expect 108"),
 (28, "Gross revenue per year", "=B26*12", R0, "Expect R285,120"),
]
for r, lab, f, fmt, note in calcs:
    put(ws, f"A{r}", lab, bold if r == 26 else base)
    put(ws, f"B{r}", f, bold if r == 26 else base, fmt); put(ws, f"C{r}", note)

header(ws, 30, ["Check vs agreed baseline", "Result", "Note"])
checks = [
 (31, "Revenue = R23,760", '=IF(ROUND(B26,2)=23760,"OK","CHECK")'),
 (32, "Hours used = 121.5", '=IF(ROUND(B20,2)=121.5,"OK","CHECK")'),
 (33, "Unsold hours = 46.5", '=IF(ROUND(B21,2)=46.5,"OK","CHECK")'),
 (34, "Hours used + unsold = hours available", '=IF(ROUND(B20+B21-B4,6)=0,"OK","CHECK")'),
]
for r, lab, f in checks:
    put(ws, f"A{r}", lab); put(ws, f"B{r}", f)
put(ws, "C31", "These three checks only pass at the agreed baseline inputs; they will show CHECK if you change an input.")
ws.column_dimensions["A"].width = 40; ws.column_dimensions["B"].width = 16; ws.column_dimensions["C"].width = 70

# ---------------- Fees ----------------
fs = wb.create_sheet("Fees")
put(fs, "A1", "Payment fee comparison and scenarios A-E (all rates ex-VAT unless stated)", title)
put(fs, "A3", "Owner VAT-registered? (Yes/No)", bold); put(fs, "B3", "No", blue, fill=yellow)
put(fs, "C3", "Open item - confirm with the owner. SARS Budget 2026 FAQ (read 18 Dec 2026): compulsory threshold R2.3m, voluntary R120k from 1 April 2026. Her ~R285k/year is under the compulsory level.")
dv = DataValidation(type="list", formula1='"Yes,No"', allow_blank=False); fs.add_data_validation(dv); dv.add("B3")
put(fs, "A4", "VAT rate"); put(fs, "B4", 0.15, blue, PCT); put(fs, "C4", "South African standard rate")
put(fs, "A5", "Fee cost multiplier"); put(fs, "B5", '=IF(B3="Yes",1,1+B4)', base, '0.00')
put(fs, "C5", "1.00 if VAT-registered (reclaimable), otherwise 1 + VAT rate")
put(fs, "A6", "Deposit per nail booking (R)", bold); put(fs, "B6", 100, blue, R, fill=yellow)
put(fs, "C6", "Assumption for scenarios C and D - set by the owner's policy")

hdrs = ["Provider (all transactions on this provider)", "Rate %", "Fixed R per txn", "Min fee R per txn",
        "Monthly fee R", "Fee on R400 job", "Fee on R40 job", "Monthly cost ex-VAT",
        "Monthly cost after VAT treatment", "% of revenue (after VAT)", "Net to owner per month", "Verification status (checked 18 Dec 2026)"]
header(fs, 8, hdrs); fs.row_dimensions[8].height = 45
prov = [
 ("Yoco Core, in person", 0.023, 0, 0, 0, "VERIFIED on yoco.com/za/pricing: R0/mo, 2.30% debit and credit up to R50k/month card sales. No R49 machine fee appears on that page."),
 ("Yoco Core, online / payment link", 0.0295, 2, 0, 0, "VERIFIED on yoco.com/za/pricing: 2.95% + R2.00 up to R50k. Standard payouts free (1-2 business days)."),
 ("Capitec Business machine", 0.0185, 0, 0, 0, "NOT VERIFIED. Capitec pages block automated reads (403). 1.85% comes from search results only; band split for under R50k unconfirmed."),
 ("PayFast card", 0.032, 2, 0, 0, "NOT VERIFIED. payfast.io blocks automated reads (403). 3.2% + R2 from search results."),
 ("PayFast instant EFT / Capitec Pay", 0.02, 0, 2, 0, "NOT VERIFIED. As above: 2% with R2 minimum from search results."),
 ("Ozow Capitec Pay / Pay by Bank", 0.015, 0, 1, 0, "VERIFIED on ozow.com/pricing: 1.5% or minimum R1.00. No Frappe/ERPNext app found. VAT treatment not stated on page."),
 ("Ozow cards", 0.0285, 0, 1, 0, "VERIFIED on ozow.com/pricing: 2.85% (R0-R249,999) or minimum R1.00."),
 ("Stitch Express Capitec Pay", 0.02, 0, 0, 0, "VERIFIED on stitch.money/express: 2% ex-VAT. Payouts R2 standard, R10 instant. Refunds free. Support pages (blocked) reportedly say 1.9% and R2.30."),
 ("Stitch Express cards", 0.0295, 0, 0, 0, "VERIFIED on stitch.money/express: 2.95% ex-VAT."),
 ("Paystack card", 0.029, 1, 0, 0, "NOT VERIFIED. paystack.com pricing page blocks automated reads (403). 2.9% + R1 from search results."),
 ("Paystack EFT / Capitec Pay", 0.02, 0, 0, 0, "NOT VERIFIED. Support article confirms EFT (via Ozow) and Capitec Pay exist and need extra KYC; fee not on it. 2%, no flat fee from search results."),
 ("Peach Growth plan, cards", 0.0295, 1.5, 0, 0, "VERIFIED on peachpayments.com/fees: 2.95% + R1.50 per txn ex-VAT, no setup or monthly fee on Growth plan."),
 ("Peach Growth plan, Capitec Pay / Pay by Bank", 0.015, 1.5, 0, 0, "VERIFIED on peachpayments.com/fees: 1.50% + R1.50 per txn."),
 ("SnapScan", 0.0295, 0, 0, 0, "VERIFIED on snapscan.co.za/merchant: starts 2.95% ex-VAT, falls with previous month's turnover (page example: 2.8% at R20k)."),
 ("iKhokha machine", 0.0275, 0, 0, 0, "NOT VERIFIED. Search results only: 2.75% up to R40k, plus R2.50 per settlement."),
]
for i, (n, p, fx, mn, mo, note) in enumerate(prov):
    r = 9 + i
    put(fs, f"A{r}", n)
    put(fs, f"B{r}", p, blue, PCT2); put(fs, f"C{r}", fx, blue, R); put(fs, f"D{r}", mn, blue, R); put(fs, f"E{r}", mo, blue, R)
    put(fs, f"F{r}", f"=MAX(Baseline!$B$8*B{r}+C{r},D{r})", base, R)
    put(fs, f"G{r}", f"=MAX(Baseline!$B$11*B{r}+C{r},D{r})", base, R)
    put(fs, f"H{r}", f"=Baseline!$B$9*F{r}+Baseline!$B$12*G{r}+E{r}", base, R)
    put(fs, f"I{r}", f"=H{r}*$B$5", base, R)
    put(fs, f"J{r}", f"=I{r}/Baseline!$B$26", base, PCT2)
    put(fs, f"K{r}", f"=Baseline!$B$26-I{r}", base, R0)
    put(fs, f"L{r}", note, base, wrap=True)
    fs.row_dimensions[r].height = 45

# provider rows: 9 Yoco in-person, 11 Capitec, 12 PayFast card, 19 Paystack EFT
put(fs, "A26", "Scenarios A-E (redefined 18 Dec 2026 after primary-source check)", bold)
header(fs, 27, ["Scenario", "Description", "Monthly cost ex-VAT", "Monthly cost after VAT treatment", "% of revenue (after VAT)", "Net to owner per month"])
fs.row_dimensions[27].height = 32
dep_fee = "MAX($B$6*B19+C19,D19)"
sc = [
 ("A", "All in-salon on Yoco Core (2.30%)", "=H9"),
 ("B", "All in-salon on Capitec machine (1.85%, unverified)", "=H11"),
 ("C", "Capitec machine in salon; deposit online via Paystack EFT/Capitec Pay; balance and R40 jobs on Capitec",
  f"=Baseline!B9*({dep_fee}+MAX((Baseline!B8-B6)*B11+C11,D11))+Baseline!B12*G11+E11"),
 ("D", "Yoco Core in salon; deposit online via Paystack EFT/Capitec Pay; balance and R40 jobs on Yoco",
  f"=Baseline!B9*({dep_fee}+MAX((Baseline!B8-B6)*B9+C9,D9))+Baseline!B12*G9+E9"),
 ("E", "Everything on PayFast card (3.2% + R2, unverified) - reference only", "=H12"),
]
for i, (k, d, f) in enumerate(sc):
    r = 28 + i
    put(fs, f"A{r}", k, bold); put(fs, f"B{r}", d, base, wrap=True)
    put(fs, f"C{r}", f, base, R); put(fs, f"D{r}", f"=C{r}*$B$5", base, R)
    put(fs, f"E{r}", f"=D{r}/Baseline!$B$26", base, PCT2); put(fs, f"F{r}", f"=Baseline!$B$26-D{r}", base, R0)
    fs.row_dimensions[r].height = 42
put(fs, "A34", "Scenarios C and D use Paystack for deposits because a free Frappe app exists for it. Ozow is cheaper (1.5%, min R1) but no ERPNext app was found.")
put(fs, "A35", "Deposit scenarios assume deposits are never refunded and the Paystack rate is the unverified search figure. Stitch refunds are free; other providers' refund-fee terms are unverified.")
put(fs, "A36", "VERIFIED = read on the provider's own page on 18 Dec 2026. NOT VERIFIED = page blocked automated reads; figure is from search results only.")
widths = {"A": 42, "B": 40, "C": 18, "D": 18, "E": 16, "F": 18, "G": 16, "H": 18, "I": 20, "J": 16, "K": 18, "L": 80}
for k, v in widths.items(): fs.column_dimensions[k].width = v

# ---------------- NoShow ----------------
ns = wb.create_sheet("NoShow")
put(ns, "A1", "No-show cost and deposit break-even", title)
put(ns, "A2", "Yellow cells are placeholders - replace with the owner's real numbers.")
header(ns, 3, ["Input", "Value", "Note"])
put(ns, "A4", "No-show rate without a deposit"); put(ns, "B4", 0.10, blue, PCT, yellow); put(ns, "C4", "PLACEHOLDER - get the real rate")
put(ns, "A5", "No-show rate with a deposit"); put(ns, "B5", 0.05, blue, PCT, yellow); put(ns, "C5", "PLACEHOLDER - assumed effect of a deposit")
put(ns, "A6", "Share of no-show slots refilled"); put(ns, "B6", 0, blue, PCT, yellow); put(ns, "C6", "0% = slot is simply lost")
put(ns, "A7", "Deposit per nail booking (R)"); put(ns, "B7", "=Fees!B6", green, R); put(ns, "C7", "Linked from the Fees tab")
put(ns, "A8", "Nail bookings per month"); put(ns, "B8", "=Baseline!B9", green, '#,##0')
put(ns, "A9", "Nail price (R)"); put(ns, "B9", "=Baseline!B8", green, R)

header(ns, 11, ["Calculation", "Value", "Note"])
rows = [
 (12, "No-shows per month without deposit", "=B8*B4", '0.0', ""),
 (13, "Monthly revenue lost without deposit", "=B12*B9*(1-B6)", R0, "At defaults: R2,160"),
 (14, "No-shows per month with deposit", "=B8*B5", '0.0', ""),
 (15, "Monthly loss with deposit", "=B14*(B9*(1-B6)-B7)", R0, "Forfeited deposits are kept by the owner"),
 (16, "Revenue protected by the deposit", "=B13-B15", R0, ""),
 (17, "Extra payment fees of deposit scheme D vs Scenario A (after VAT)", "=Fees!D31-Fees!D28", R, "Negative = deposit scheme is cheaper"),
 (18, "Net monthly gain from deposits", "=B16-B17", R0, ""),
 (19, "Net annual gain from deposits", "=B18*12", R0, ""),
]
for r, lab, f, fmt, note in rows:
    put(ns, f"A{r}", lab, bold if r in (18, 19) else base); put(ns, f"B{r}", f, bold if r in (18, 19) else base, fmt); put(ns, f"C{r}", note)
put(ns, "A21", "Break-even: no-show rate with deposit at which the deposit gain is zero")
put(ns, "B21", "=IF(B9*(1-B6)-B7=0,\"n/a\",(B13-B17)/(B8*(B9*(1-B6)-B7)))", base, PCT)
put(ns, "C21", "If the real rate with a deposit is below this, deposits pay for themselves")
ns.column_dimensions["A"].width = 62; ns.column_dimensions["B"].width = 16; ns.column_dimensions["C"].width = 60

# ---------------- Notes ----------------
nt = wb.create_sheet("Notes")
put(nt, "A1", "Legend, assumptions, open items", title)
lines = [
 ("Colours", "Blue text = input. Black = formula. Green = link to another tab. Yellow fill = assumption to confirm."),
 ("Cells to edit", "Baseline B4:B12. Fees B3, B6 and each provider's B:E. NoShow B4:B6."),
 ("Baseline", "Inputs supplied by the user. At these inputs: revenue R23,760/month, 108 transactions, 121.5 hrs used, 46.5 hrs unsold, 72.3% utilisation."),
 ("VAT", "All provider rates are ex-VAT. 'After VAT treatment' multiplies by 1.15 unless Fees!B3 = Yes."),
 ("Unverified", "Stitch payout fee (R2 vs R2.30) and Capitec Pay rate (1.9% vs 2%); Zapper direct, Ozow own %, SumUp SA, Adumo, Netcash card rates, PayShap fees, Yoco machine fee, Capitec 1.85% (conflicting sources)."),
 ("Not covered", "FNB, Standard Bank, Absa, Nedbank merchant machines; Stitch rate for non-Capitec banks; Yoco Online."),
 ("Sources", "yoco.com/za/pricing; payfast.io/fees; knowledgebase.ikhokha.com/ikhokha-transaction-rates; capitecbank.co.za/business/transact/card-machines; mctaba.com Capitec merchant rates; peachpayments.com/fees; support.paystack.com Pay with EFT; help-express.stitch.money (processing fees)."),
]
for i, (k, v) in enumerate(lines):
    put(nt, f"A{3+i}", k, bold); put(nt, f"B{3+i}", v, base, wrap=True)
nt.column_dimensions["A"].width = 16; nt.column_dimensions["B"].width = 110
for i in range(len(lines)): nt.row_dimensions[3+i].height = 32

import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "payment-model.xlsx"
wb.save(OUT)
