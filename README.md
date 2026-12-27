US statistics file wedding planners, bail bondsmen and escort services under the same industry. Here is every code in the 2022 North American Industry Classification System (NAICS), the standard US federal agencies use to classify businesses by what they do: 2,125 codes, from 20 broad sectors down to 1,012 detailed six-digit industries, each with its title, level, parent code and official description. It is the lookup table needed to join business data from the Census Bureau, the Bureau of Labor Statistics, the Small Business Administration (whose size standards are set by NAICS code) and others.

## What stands out

- **Manufacturing holds a third of the detailed industries**: 346 of the 1,012 six-digit codes, against 69 for wholesale trade and 64 for agriculture, forestry, fishing and hunting.
- **Some big parts of the economy get few codes.** Professional, scientific and technical services has 49 six-digit industries; management of companies has 3.
- **About two in five codes are shared across North America.** 799 of the 2,125 codes are common to the US, Canada and Mexico. Most of the rest are six-digit codes, the level each country sets for itself. That doesn't make them all US-only: 324 of the 1,012 just repeat a shared five-digit code.

## Data

- `data/naics-2022.csv`: one row per code (2,125 rows): code, title, number of digits, level (sector, subsector, industry group, NAICS industry, national industry), parent code, sector, whether the code is shared with Canada and Mexico, and the official description.
- `data/sectors.csv`: the 20 sectors, with the number of subsectors and six-digit industries in each.

Codes are text, so leading characters and the three range sectors (31-33 Manufacturing, 44-45 Retail Trade, 48-49 Transportation and Warehousing) keep their form; a three-digit code's parent is its range sector. A six-digit code ending in 0 usually repeats its five-digit parent with no extra US detail; in that case the five-digit code's description just points to the six-digit one, as in the Census Bureau's file. 154 four-digit industry groups have no description of their own in the source and are left blank. The Census Bureau's marks for changes since 2017 are not carried over.

## Source and licence

US Census Bureau, [North American Industry Classification System](https://www.census.gov/naics/), 2022 edition: the [structure](https://www.census.gov/naics/2022NAICS/2022_NAICS_Structure.xlsx), [descriptions](https://www.census.gov/naics/2022NAICS/2022_NAICS_Descriptions.xlsx) and [two- to six-digit codes](https://www.census.gov/naics/2022NAICS/2-6%20digit_2022_Codes.xlsx) workbooks, kept in `archive/`. A work of the US federal government, in the public domain in the US, and so is this package. Please credit the US Census Bureau.

## Upkeep

Frozen snapshot of NAICS 2022, built on 19 December 2026. NAICS is revised every five years; when the next edition is published, adding it means fetching its workbooks into `archive/` and running `python3 scripts/build.py` (it needs openpyxl), which checks that every code has a parent.
