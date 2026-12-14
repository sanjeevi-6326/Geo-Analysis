# Geographic Analysis: Tamil Nadu District Sales

**Bottom line:** West and North give 68.2% of sales (₹340.7 lakh of ₹499.2 lakh). Chennai and Coimbatore are the top districts.

![Map](sales_map.png)
![Regions](region_chart.png)

| Region | Districts | Sales (₹ lakh) | Share | Average per district (₹ lakh) |
|---|---|---|---|---|
| West | 4 | 181.8 | 36.4% | 45.4 |
| North | 3 | 158.9 | 31.8% | 53.0 |
| South | 3 | 89.0 | 17.8% | 29.7 |
| Central | 2 | 69.5 | 13.9% | 34.8 |

## Patterns
- West has the highest total, partly because it has the most districts in this data.
- North has the highest average, led by Chennai.
- South has the lowest average; Madurai is its strongest district.

## Recommendation
Keep stock strong in Chennai and Coimbatore. Test a campaign in Madurai first, and track sales before extending it across the South.

## Method and choices
A bubble map places each district at its approximate headquarters location; bubble area shows sales. It does not draw district boundaries. Totals and averages are both shown, because the region groups have different sizes and are my own grouping.

## Limitations
Sales are simulated. Only 12 districts are covered. Population and store count are not considered.

## What I would do differently next time
Use a district boundary file for a filled map, and compare sales per lakh people.

## Run
`python geo.py` (needs pandas, matplotlib)
