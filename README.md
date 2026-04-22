# Genii CRM

Custom CRM Module for ERPNext / Frappe — built for Homegenii / Genii Holdings, a factory-built housing developer in Central California.

## Phase 1 MVP Features

- **County Mapping** — Auto-assign salespeople based on California county
- **Communication Log** — Unified timeline for calls, emails, meetings, notes on Leads/Opportunities
- **Lead Scoring** — Configurable scoring engine (Location, Lot Size, Zoning, Motivation, Budget)
- **Custom Fields** — Extended Lead, Opportunity, Customer, and Project doctypes
- **Pipeline Kanban Enhancements** — Color-coded deal cards by staleness
- **Auto-Assignment** — Territory and salesperson assignment based on county
- **Pipeline Value Report** — Weighted forecast and deal metrics by salesperson/territory
- **CRM Hub Workspace** — Centralized navigation for the sales team
- **Sell Your Land Web Form** — Public lead capture form
- **At-Risk Flagging** — Daily scheduled job flags stale opportunities

## Installation

```bash
# Clone or copy the app into your bench apps directory
cp -r ~/genii_crm /home/frappe/frappe-bench/apps/genii_crm

# Install the app
bench install-app genii_crm

# Migrate to create doctypes and fixtures
bench migrate
```

## Post-Install Setup

See `SETUP.md` for detailed configuration steps:
1. Create Sales Person records (Mark, John)
2. Create Territory records (Bay Area, Central Valley)
3. Create County Mapping records
4. Configure Lead Score weights
5. Set up Opportunity Stages and Types
6. Configure Web Form hosting

## Compatibility

- ERPNext v16.x / Frappe v15+
- Tested on Docker deployment at https://erp.geniinow.com
