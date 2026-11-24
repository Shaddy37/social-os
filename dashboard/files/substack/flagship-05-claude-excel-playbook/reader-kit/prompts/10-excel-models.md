# 10 Tested One-Prompt Business Models for Claude + Excel

Paste the **Shared Rules Footer** at the bottom of ANY prompt below so every sheet uses live formulas, Wall Street blue inputs, and zero #DIV/0! bugs.

## Shared Rules Footer (Append to every prompt)
- Isolate all editable assumptions on Tab 1 (`Assumptions`) formatted in Blue (`#0000FF`).
- Use live Excel formulas (`SUM`, `SUMIF`, `IF`, `ROUND`, `MAX`) in Black (`#000000`) and Green (`#008000`) for cross-sheet links. NEVER hardcode totals.
- Wrap every division in `IF(den>0, num/den, 0)` so `#DIV/0!` is impossible.
- Currency `$#,##0.00`, percentages `0.0%`, freeze header rows, auto-fit all column widths.

---

### 1. SaaS Unit Economics & 12-Month P&L
Build `saas-unit-economics.xlsx` with Tabs: `Assumptions` (starting users, monthly signups, signup growth %, monthly churn %, ARPU, variable COGS %, fixed OpEx, CAC) + live KPI summary (Gross Margin %, Lifetime Months, LTV, LTV:CAC, CAC Payback, Yr-1 Revenue, Yr-1 Net Profit, M12 ARR) and `Monthly_PL` (Months 1-12 + Year 1 Total row).

### 2. Agency / Consulting 36-Month Retainer & Exit Model
Build `agency-36m-model.xlsx` covering active retainers, average monthly fee, contractor COGS %, client churn %, sales capacity, monthly P&L for 36 months, EBITDA margin, and a valuation sensitivity box at 3x, 5x, and 7x EBITDA.

### 3. Solo Freelancer Quarterly Tax & Cash Runway Planner
Build `freelancer-tax-runway.xlsx` tracking monthly client invoices, deductible business expenses, automatic quarterly tax set-aside %, monthly living draw, ending net cash balance, and a live `Runway Months` alert formula.

### 4. Paid Substack / Newsletter 24-Month Revenue Forecaster
Build `newsletter-24m-model.xlsx` modeling weekly free subscriber adds, churn, free-to-paid conversion %, annual vs monthly split, Substack (10%) + Stripe processing fees, and net monthly creator take-home.

### 5. AI SaaS Pricing Tier & Token-Margin Stress Tester
Build `ai-pricing-margins.xlsx` comparing 3 tiers ($19, $49, $149) against light, average, and heavy power-user LLM token/API consumption per month, flagging any user tier whose gross margin drops below 65%.

### 6. Client Project Scope & Fixed-Fee Quote Calculator
Build `project-quote-calculator.xlsx` with deliverable rows, estimated hours, internal hourly cost, risk buffer %, revision contingency %, target gross margin %, and automatic fixed-fee vs 3-milestone payment schedule.

### 7. Content Distribution ROI & Cost-Per-Subscriber Tracker
Build `content-roi-tracker.xlsx` logging weekly hours and tool costs per platform (Substack, LinkedIn, Instagram, X, YouTube) against net new subscribers and booked calls, calculating subscribers/hour and effective cost per lead.

### 8. 12-Month SaaS Cohort Retention Heat Matrix
Build `cohort-retention.xlsx` tracking Jan-Dec signup cohorts across Month 0 through Month 12 active users, auto-computing retention % formulas, weighted average retention curve, and implied steady-state churn.

### 9. 12-Month SaaS Subscription Burn & Savings Simulator
Build `saas-burn-audit.xlsx` listing every monthly/annual software tool, annualized cost, usage score (1-5), a `Keep / Clone / Cancel` flag column, and live `SUMIF` cards showing exact annual cash reclaimed.

### 10. Digital Product Launch Break-Even & Profit Planner
Build `launch-breakeven.xlsx` modeling product price, launch discount %, affiliate split %, payment fees, ad spend, expected conversion rate, exact break-even unit count, and sensitivity matrix across 5 traffic levels.
