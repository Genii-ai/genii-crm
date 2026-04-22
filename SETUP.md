# Genii CRM — Post-Install Configuration Guide

## 1. Create Sales Persons

Navigate to **Selling > Sales Person > New**

Create the following:
- **Mark** — Bay Area Land / Modular Sales
- **John** — Central Valley Land Acquisition
- **Amber** — Business Manager / Fallback

## 2. Create Territories

Navigate to **Selling > Territory > New**

Create:
- **Bay Area** — parent: All Territories
- **Central Valley** — parent: All Territories

## 3. Create County Mapping Records

Navigate to **CRM Hub > County Mapping > New**

| County | Territory | Sales Person |
|---|---|---|
| Santa Clara | Bay Area | Mark |
| San Mateo | Bay Area | Mark |
| Alameda | Bay Area | Mark |
| Contra Costa | Bay Area | Mark |
| San Francisco | Bay Area | Mark |
| Marin | Bay Area | Mark |
| Sonoma | Bay Area | Mark |
| Napa | Bay Area | Mark |
| Solano | Bay Area | Mark |
| Fresno | Central Valley | John |
| Tulare | Central Valley | John |
| Merced | Central Valley | John |
| San Benito | Central Valley | John |
| Madera | Central Valley | John |
| Kings | Central Valley | John |
| Kern | Central Valley | John |

## 4. Configure Lead Score Weights

Navigate to **CRM Hub > Lead Score Config > New**

Create one record with these default weights (must total 100):

| Component | Weight |
|---|---|
| Location | 30 |
| Lot Size | 20 |
| Zoning | 20 |
| Motivation | 20 |
| Budget | 10 |

## 5. Verify Opportunity Types

Ensure these Opportunity Types exist (CRM > Settings > Opportunity Type):
- Land Acquisition
- Modular Sale
- ADU Sale
- Duplex Sale
- Refinance
- LP Investment

## 6. Configure Web Form

The "Sell Your Land" web form is available at:
`/sell-your-land` on your Frappe site.

To make it public:
1. Go to **Website > Web Form > Sell Your Land**
2. Check **Login Required = No**
3. Check **Published**
4. Set **Route** = `sell-your-land`

## 7. Scheduled Jobs

The daily "At Risk" check runs automatically via Frappe's scheduler.

Ensure scheduler is enabled:
```bash
bench enable-scheduler
```

## 8. Optional: Import County Mapping via Data Import

Use Frappe Data Import tool with the County Mapping doctype for bulk setup.
