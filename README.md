# ASES Cost Manager

Construction cost management in one web page. It covers unit-rate analysis, bills of quantities, take-off, interim payment certificates, rebar scheduling and contract administration. All prices are in Ethiopian Birr.

Open `index.html` in a browser. There is nothing to install. Your work is saved in the browser's local storage; use **Settings & Backup** to export it.

## What it does
- **Rate book:** 791 unit-rate analyses (materials × factor + labour + equipment + overhead & profit). Change a resource price and every rate and BOQ updates.
- **Projects & BOQ:**
  - priced from the rate book or at fixed contract rates
  - cover page, PDF and Excel export with linked formulas
  - estimate check, and the resources required
- **Take-off sheet:** dimensions with deductions; procurement quantity uses a waste factor.
- **Payment certificates:**
  - work executed, materials on site, escalation
  - retention, advance repayment and VAT
  - one-page PDF and a linked Excel workbook
- **Rebar schedule:**
  - BS 8666 / IS 2502 bar shapes with automatic cut lengths
  - weights by diameter
  - a cutting plan that gives the 12 m bars to order, with offcuts and scrap
- **Contract admin:** variations, bonds and insurances, a risk register and a site diary, with expiry alerts.
- **Progress & cash flow.**
- **Knowledge base and AI assistant.** The assistant needs a host that provides a model.
- **Settings → Self-check:** runs every core formula against reference answers.

## Sample data
The two sample projects ("Sample G+4 Residential — estimate" and "— payment certificates") and every company and contact in this edition are invented. Replace them with your own work.

Prices are the ASES Cost July 2017 analyses escalated to an Aug 2026 market level. Check them against current quotations before you use them.

## Rebuild
Edit `source/app_template.html` or `source/sample-data.json`, then run:

    python source/build.py

## Licence
GNU Affero General Public License v3.0 or later; see `LICENSE` and `NOTICE`. If you run a modified version for other people over a network, you must offer them its source code.
