# Datasets

One section per dataset, written before any analysis, updated whenever we learn
something new. The point is to know the traps before they show up in a chart.

Status key used below: **read** means the documentation and the file itself
were both inspected; **file only** means the file was inspected and the method
documentation still has to be read; **not yet pulled** means the section is a
placeholder and nothing from that source may be charted until it is filled in.

---

## Project Tycho 2.0, United States condition files (University of Pittsburgh)

Status: read (README in each zip, file profile of all 92 US files on October 1, 2026).
The method paper (van Panhuis et al., JAMIA 2018, doi:10.1093/jamia/ocy123) still
has to be read in full.

**What it is.** Counts of reported cases of one disease in one place for one
time interval. One row is one count: a state, city or (rarely) county, a start
date, an end date and a number. The counts were copied from the weekly federal
notifiable disease reports (today's National Notifiable Diseases Surveillance
System, NNDSS) and its printed forerunners.

**Where it comes from.** Zenodo community `projecttycho`, one record per
disease. 95 US records; we downloaded 92 (all but COVID-19 and the two older
multi-disease "Level 1" and "Level 2" bundles). Each is a zip with one CSV of
20 columns and a README. No login. `scripts/01_fetch_tycho.py` re-downloads.

**Version and vintage.** Version 2.0, dated April 1, 2018. The project is not
being updated. Nothing after 2017 will arrive from this source.

**Coverage.** State-level weekly rows by disease (first to last year with a
state row that is not part of a running total):

| Disease | State weekly rows | Running-total rows |
|---|---|---|
| Measles | 1909 to 2001 | 1965 to 2001 |
| Pertussis (whooping cough) | 1909 to 2017 | 1983 to 2017 |
| Mumps | 1967 to 2017 | 1970 to 2017 |
| Diphtheria | 1920 to 1981 | 1956 to 1981 |
| Hepatitis A | 1966 to 2007, then "acute type A" 2006 to 2017 | 1988 to 2017 |
| Polio (acute poliomyelitis) | 1921 to 1971 | 1956 to 1965 |
| Rubella | 1966 to 2017 | 1970 to 2017 |
| Varicella (chickenpox) | 1972 to 2017 | 2002 to 2017 |
| Smallpox | 1900 to 1952 | none |

All counts are direct copies of what was reported. Tycho fills nothing in. The
gaps are real gaps: **a week with no report is simply absent from the file**,
while a reported zero is present as a zero. So a yearly sum of weekly rows
undercounts whenever weeks are missing, and the number of weeks present has to
be carried next to every yearly figure. The coverage check (`11_coverage.py`)
measures this by disease, state and year.

**Which year a week counts in.** Each weekly row is counted in the year that
holds the middle day of its week (start date plus three days), which is how
CDC's MMWR weeks are assigned to years. A running-total series is dated a week
after its start, because an MMWR year can begin in the last days of December.
Dating weeks by start date instead would move some of them: Alaska measles 1958
is 1,259 cases over 46 weeks as built, and would be 1,231 over 45 weeks.

**Changes over time.**
- Two kinds of series are mixed in one file. `PartOfCumulativeCountSeries = 0`
  is a count for that week alone. `= 1` is a running total from the start of
  the year to that week. Adding the two together double counts. Later years
  often have only the running total for a disease.
- Many early years have city rows as well as state rows. City rows are not a
  breakdown of the state row and must not be added to it.
- Hepatitis A is split across two files with different condition names
  ("Viral hepatitis, type A" and "Acute type A viral hepatitis") that overlap
  in 2006 and 2007. Polio is split across "Acute poliomyelitis", "Acute
  paralytic poliomyelitis", "Acute nonparalytic poliomyelitis" and "Infantile
  paralysis"; the paralytic and nonparalytic files are parts of the first, not
  additions to it.
- Which diseases a state had to report, and what counted as a case, changed
  many times over the century. National case definitions were first
  standardized in 1990. Counts before and after are not strictly the same
  measure.
- Alaska and Hawaii appear before statehood only in some years.

**Gaps found once the files were summed by year** (see `data/COVERAGE.md`,
rebuilt by `scripts/11_coverage.py`). These are whole runs of years where the
weekly reports did not list the disease by state, so Tycho has nothing:
- Whooping cough: no state rows 1956 to 1973, and few before 1938. (Filled from
  CDC's scanned annual summaries; see the annual tables section.)
- Measles: state rows thin out after 1991 and stop in 2002.
- Hepatitis A: Tycho has no New York State row at all for 1966 to 1992, and its
  weekly rows add to 6% to 38% less than CDC's printed national total in every
  one of those years. (Replaced by CDC's scanned annual summaries on October
  10, 2026; Tycho hepatitis A is no longer used on the page.)
- Mumps: no state rows 2003 to 2010. Rubella: none 2003 to 2014.
- Polio: stops in 1971. Diphtheria: thin after 1960, stops in 1981.
- In the low-count years (roughly 1975 on) the weekly rows cover only a
  handful of weeks per state, so the weekly sum is not usable and the year-end
  running total is used instead.

**The year-end running total is provisional, and it is low.** Summed over
states it runs about 5% to 35% under the final national counts CDC printed
later (checked by eye against well-known national totals for a dozen years;
those totals are not used anywhere in the build). For measles in the 1980s and
1990s the running totals are erratic in both directions (the running total
fell during the year, or the weekly rows add to more than the running total).
The build marks such rows (`check = 1`) and the page says so on hover. CDC's
final annual tables now replace Tycho for those measles years, so none of the
flagged rows is on the page for the five diseases shown.

**A sum of weekly reports is treated as the year's count, and it is usually
low.** Most Tycho state-years have fewer than 52 weekly reports. Against CDC's
own printed national totals (from the ten-year tables in the annual summaries),
the page's weekly sums for 1944 to 1955 run from 0.6% over to 17.8% under for
measles, from 0.2% over to 13.0% under for whooping cough, and from 2.3% over
to 9.1% under for all polio (independent tie-out, October 10, 2026). The
years built this way were measles, whooping cough and polio before 1956; since October 13, 2026 those come from the Public Health Service annual tables (see that section), and weekly sums remain only for Alaska and Hawaii before statehood. On the page a state-year with fewer than 48 weekly
reports is drawn faded, the hover says how many of 52 weeks are missing, and the
United States figure is faded and marked "incomplete" when the reporting states
hold under 90% of residents or most of them are short of weeks.

**New York has no state row in Tycho in some years.** Polio 1964 to 1971,
hepatitis A 1966 to 1992 and measles 1964 to 1967. All three are now replaced by
the scanned final tables, so the gap no longer reaches the page. Tycho also had
fewer and fewer states with any polio row after 1961 (49 in 1961, 7 in 1971);
the final tables print a dash (no reported cases) for those states, so they now
show as zero and not as no data.

**Polio is two different measures.** Tycho's "acute poliomyelitis" is all
reported polio, paralytic and non-paralytic (1955: 28,985 in all, of which
13,850 paralytic in CDC's table). By Eric's decision of October 10, 2026 the
page uses paralytic polio wherever the annual tables print it, which is from
1956: the Tycho all-polio series is now used only before 1956. The step from
1955 to 1956 on the page is therefore partly a change of measure. The paralytic
counts are as first printed each year (1993 to 1995: 3, 0 and 2 nationally;
CDC's later historical table gives 4, 8 and 7, with no state breakdown of the
revision; across 1975 to 1999 the later table differs in 24 years and is lower
in five of them). The hover and the page footer say all of this.

**Suppressed, censored or masked values.** None. Counts are as published.

**Missing data.** Absent row means no report, not zero. Never treat a missing
state-year as zero. A state-year with no rows is "no data".

**Revisions.** None; the file is frozen. The underlying weekly reports were
provisional when printed, so a Tycho yearly sum can differ from the final
annual figure CDC printed later in its annual summary.

**Units and rounding.** Whole cases. `Fatalities = 1` rows are deaths, not
cases, and are excluded.

**Known quirks.**
- Measles rows carry `PlaceOfAcquisition` (domestic, abroad, not stated) in
  later years. Domestic and abroad are parts of the total for those years.
- Polio and hepatitis B have age-split rows (`AgeRange` other than 0-130).
  Only 0-130 is used.
- Gonorrhea and malaria have civilian and military rows. Not used here.
- Varicella was never reportable in every state. Its state coverage is patchy
  for the whole record, which is why it is not a candidate disease even though
  its raw total is large.

**Uncertainty.** The publisher gives none. These are reported cases, not
infections. Reporting was far from complete for common childhood diseases:
CDC has long said that only a small share of measles cases were reported
before the vaccine. The share reported is not known by state and year, so the
viz shows reported cases and says so.

**License and attribution.** CC BY 4.0. Cite each dataset by DOI, for example:
Van Panhuis, W., Cross, A., Burke, D., Counts of Measles reported in UNITED
STATES OF AMERICA: 1888-2002 (version 2.0, April 1, 2018): Project Tycho data
release, DOI: 10.25337/T7/ptycho.v2.0/US.14189004.

---

## NNDSS Weekly Data (CDC, data.cdc.gov `x9gk-5huc`)

Status: file only.

**What it is.** The current weekly notifiable disease tables in one long file.
One row is a reporting area (state, region, territory or US total), an MMWR
year and week, and a disease label, with the count for that week, the running
total for the year, and the running total for the same week of the prior year.

**Where it comes from.** `https://data.cdc.gov/api/v3/views/x9gk-5huc/export.csv`,
about 280 MB, no login. This is CDC's newer export; the old `/api/views/x9gk-5huc/rows.csv`
download was retired in December 2026. The export writes counts of 1,000 or more
with a thousands comma ("1,003"); `02_fetch_cdc.py` removes those commas, for this
file and the two vaccination files, before any script reads them.

**Version and vintage.** Updated weekly; pulled November 11, 2026 (file updated
November 11, 2026). Covers MMWR 2022 week 1 to 2026 week 44, which ends
November 7, 2026. (The first pull, October 1, ran to 2026 week 38; refreshing
it changed no value for 2021 to 2025.)

**Coverage.** 2022 to 2026 directly; 2021 through the prior-year column. All
states. Direct counts; nothing filled.

**Changes over time.** Disease labels are split in ways the older data is not:
"Measles, Indigenous" and "Measles, Imported" (summed for the total);
"Poliomyelitis, paralytic" (used) and "Poliovirus infection, nonparalytic"
(not used). The hepatitis A label changed from "Hepatitis, A, acute" (2022,
2023) to "Hepatitis A, Confirmed" (2024 on); both appear in weeks 45 to 49 of
2023. Confirmed-only is a narrower count, so 2024 on is not strictly the same
measure as before. Diphtheria has no state rows in this file.

**Reporting areas.** New York City reports apart from the rest of New York.
The build adds the two. Area names switch from upper case to mixed case in
2025.

**Suppressed, censored or masked values.** Flag columns carry marks: `-` (no
reported cases), `N` (not reportable in that state), `U` (unavailable), `NN`
(not nationally notifiable), `NP` (not a reporting priority, to be confirmed
in the table notes). `N` and `U` are not zero and are shown as "no data".

**Missing data.** See flags. A blank count with `-` is a zero by CDC's note.

**How late reports change the count (measured).** Whooping cough for 2022 was
2,388 in the last week of 2022 and 3,044 when the same year was printed a year
later, 27% more. So for year Y the build takes the prior-year column from the
last week of Y+1. 2025 rests on its own last week and is marked provisional on
the page. 2024 is the prior-year column a year later: closer to final, but
still not a final annual table, and the page says so.

**Revisions.** Weekly counts are provisional and are revised for months. The
week 52 or 53 running total is not the final annual count. Where the final
annual table exists (see next section) it replaces the provisional number.
**2026, year to date (added November 11, 2026).** The map's last year is 2026,
taken from the running total in the file's last week (week 44, ending November
7, 2026), for every state and disease, and marked provisional and "through
November 7" everywhere it appears. There is no 2026 population estimate yet,
so 2026 rates use each state's 2025 population; the page says so. A rate for
ten months runs lower than a full year would, so a state near a color cutoff
can show one step lower; the page says this too. The tie-out script compares
every 2026 state and disease cell with this file.

**Units and rounding.** Whole cases.

**Known quirks.** The prior-year running total at a given week is what was
known a year later, so it is closer to final than the same-year figure.

**Uncertainty.** None published. Provisional.

**License and attribution.** US government work, public domain. Credit CDC,
National Notifiable Diseases Surveillance System.

---

## NNDSS annual tables and MMWR Summary of Notifiable Diseases (CDC)

Status: read. Full per-year notes (document, page, table, marks, cutoff date)
are in `data/raw/bridge/NOTES.md`; the extract is rebuilt by
`scripts/02b_fetch_annual_summaries.py`.

**What it is.** The final yearly count of each notifiable disease by state.
Printed each year in MMWR as the "Summary of Notifiable Diseases" (to 2015),
then as "NNDSS Annual Tables" (2016 on).

**Where it comes from.** 1993 to 2015: Table 2 of each MMWR summary, read from
the text layer of the issue PDF on cdc.gov. 2016 and 2018 to 2022: tab-delimited
annual tables on CDC Stacks. 2023: PDF on Stacks. **2017: the Stacks records
redirect to 2018 and their files return 404, so the 2017 tables come from
Internet Archive captures of CDC's own files** (the rows match the first
captures from December 2018). 1956 to 1992: scanned summaries on Stacks, using
the OCR text already in the PDF and, where it is damaged, the page image.

**Coverage.** All seven diseases for every year 1993 to 2023, all 51 areas.
Before 1993 the scanned annual summaries are used, read for mumps from 1968,
for whooping cough from 1956 (October 6, 2026), for hepatitis A from 1966 and
for measles from 1956 (October 10, 2026). Every scan year
kept passes a strict test: every state cell readable, the states add to each
printed division row, and the divisions add to the printed U.S. row. Where the
scan's text layer is damaged, cells were read from the page image and are
listed in `checks_image_cells.csv` (35 whole columns were read this way:
whooping cough 1960 and 1981, measles 1960 and 1981, hepatitis A 1967 and 1977, and 29 years of paralytic polio). The last year filled was
1970 whooping cough: New York City and Virginia are each printed "163" followed
by a stray mark with no footnote. Two independent readers read 163 for both,
the column then adds to every division total and to the U.S. total of 4,249,
and Eric accepted the reading on October 12, 2026.

**Second reading of the older columns (October 10, 2026).** Four fresh readers,
who had not seen the first reading, read these columns again by eye from the
page images before opening the table: whooping cough 1956 to 1992, and mumps
and measles 1968 to 1992 (measles 1983 to 1992 as its two printed columns,
indigenous and imported). That is 87 columns and about 4,400 state cells. No
state value differed from the table, and every column adds to its printed
division and U.S. totals. What the readers could not settle by eye:

- **Arkansas whooping cough 1958:** the last digit is damaged (5 or 6). The
  division total needs 156, which is the value used.
- **Measles 1981:** the page curves at the left edge, so states were matched to
  numbers by their order inside each division. A swap of two states in one
  division cannot be ruled out from the page; both readings agree.
- **Arizona mumps and whooping cough 1975 and 1976** print a dash (shown as
  zero) between years printed "NN" (1973, 1974, 1977). The dash may mean not
  reported; the page does not say.
- **Kansas whooping cough 1959** prints an asterisk whose footnote is not on
  the page; it shows as no data.
- **1970 whooping cough:** the second reader also reads New York City and
  Virginia as 163, each followed by a stray mark, and with those readings the
  column adds to every division total and to the U.S. total of 4,249. Accepted
  by Eric on October 12, 2026 and filled.
- **Measles counts printed with a rubella footnote:** Nebraska 1956 (2,289),
  1957 (322) and 1958 (1,519); Mississippi 1957 (1,290), 1967 (678), 1968
  (248) and 1969 (221); South Carolina 1964 (4,269). Found by the independent
  tie-outs of October 15, 2026. The page shows the printed counts, and its
  hover, state notes and "About this data" section repeat the footnote, as they
  do for the hepatitis A footnotes below.

Where New York is printed as two rows and one of them is a dash, the table's
note now says which ("(NYC -)" or "(upstate -)"), and a summed New York value
that used a page-image reading says it is the sum of both rows.

**Mumps 1968 to 1992 (added October 6, 2026).** Read from the scanned summaries
for every year 1968 to 1992, with the same three-level sum test. Where the scan's
text layer was damaged, 112 cells (91 state rows) were read from the page
image and are listed in `checks_image_cells.csv`. Two 1971 cells are misprinted ("-99" for DC,
"8.784" for Ohio); Eric accepted the readings 99 and 8,784 on October 6, 2026,
and the flags record it. 1981 uses the by-area-and-age mumps table, since that
year's general table has no mumps column. States printed NN (not notifiable)
show as no data, and the build no longer fills them from Tycho. In 1968 to 1973
upstate New York is NN while New York City is printed; by Eric's decision New
York shows the City's count, labeled "New York City only" on the page.

**Hepatitis A 1966 to 1992 (added October 10, 2026).** Read from the scanned
summaries for every year 1966 to 1992, with the same three-level sum test, in
place of the Project Tycho weekly rows used before. The national sum on the page
now equals CDC's printed U.S. total in each of those years, except 1985 and 1986
(see below). 229 cells (192 state rows) were read from the page image and are
listed in `checks_image_cells.csv`; two whole columns were read this way (1967
and 1977), because the scan's text layer has no usable United States row on
those pages. Things a reader of these years should know:
- **The column changes name and meaning.** It is "Hepatitis, infectious" from
  1966 to 1971, "Infectious (A)" in 1972 and "Hepatitis A" from 1973. The 1973
  issue says its hepatitis A figures include viral hepatitis of unspecified
  type, and that A, B and unspecified have been reported separately since
  January 1, 1974. Part of the fall from 50,749 cases in 1973 to 40,358 in 1974
  is that change in what was counted. Before 1966 the tables print infectious
  and serum hepatitis as one figure, so the record starts in 1966.
- **New York has no figure for 1985 and 1986.** New York City is printed "NA" in
  both years. The 1985 issue says 4,636 suspect hepatitis cases were reported in
  the City but "were not confirmed or distributed by type". The rest of the
  state reported 618 cases in 1985 and 520 in 1986; those are in the printed
  U.S. totals (23,210 and 23,430) but not on the page, which shows New York as
  no data (Eric's decision, October 10, 2026: an upstate-only figure is not
  shown).
- **Georgia 1974 is printed "NA"** (data not available) and shows as no data.
- **Footnoted cells kept as printed:** Louisiana 1966, 1967, 1968 and 1969 "includes
  serum hepatitis"; Tennessee 1977 "includes hepatitis, unspecified"; New York
  City 1977 to 1984 carries a note that its cases were classified by a blood
  test for hepatitis B.
- **Georgia 1976** prints hepatitis B and unspecified hepatitis as "NA" with no
  footnote, so its hepatitis A figure (1,382) may include cases other states
  split out.
- **Re-read.** Two fresh agents re-read all 27 years of this column from the
  page images, state by state, on October 10, 2026 (1,377 state cells). No cell
  differed from the table.

**Measles 1964 to 1967 (added October 10, 2026).** Read from the scanned
summaries with the same sum test, in place of Project Tycho, which has no New
York State row for these four years and adds to less than CDC's printed total
(1964: 403,660 against 458,083). The page sum now equals the printed U.S. total
in all four years: 458,083, 261,904, 204,136 and 62,705. Ten cells were read
from the page image. Kansas is printed NN (not notifiable) for 1964, 1965 and
1966 and shows as no data, as it did before (Tycho has no Kansas measles rows
for those years either).

**Measles 1956 to 1963 (added October 10, 2026).** Read from the scanned
summaries the same way, replacing Tycho weekly sums that ran up to 14% under
CDC's printed totals in these years (1963: 332,057 against 385,156). All eight
years pass the sum test; the printed U.S. totals are 611,936; 486,799; 763,094;
406,162; 441,703; 423,919; 481,530; 385,156. 134 cells were read from the page
image, including the whole 1960 column. Kansas is printed as not notifiable from
1957 to 1963 and shows as no data; that drops two small Tycho figures (13 cases
in 1957, 71 in 1958). Alaska before 1959 and Hawaii before 1960 are not in the
annual table (not yet states), so their weekly territorial reports are kept from
Tycho; the page sum for 1956 to 1959 is therefore the printed U.S. total plus
those territories. One cell is misprinted: Hawaii 1963 is printed "3.623" and
read as 3,623, the only value that fits the Pacific and U.S. sums; Eric accepted
that reading on October 10, 2026, and the flag records it.

**Paralytic polio 1956 to 1992 (added October 10, 2026).** Read from the
"Paralytic" column of the scanned summaries for all 37 years, each passing the
sum test. Printed U.S. totals run from 7,911 (1956) and 2,525 (1960) down to 106
(1964), 31 (1970), 8 (1980) and 4 (1992). From 1965 to 1977 the column is in the
table of low-frequency diseases, and in most later years it is nearly all dashes
that the scan's text layer drops, so for 29 years the whole column was read from
the page image (1,852 cells in all, the great majority of them dashes). Alaska
before 1959 and Hawaii before 1960 are not in the table and keep their Tycho
all-polio counts.

**Checks run.** State sum against the printed U.S. row: 461 disease-years, no
mismatch. PDF against the separately parsed HTML edition, 2007 to 2015: 66
disease-years, no cell differs. Measles against Our World in Data's hand
transcription: 871 of 874 state-years identical (the comparison has only one or two states a year before 1978, so it says little about 1968 to 1977); in the 3 that differ our value
is what the CDC table prints and it adds to the printed total.

**Changes over time.**
- Measles is printed as "indigenous" and "imported" before 2008; the total is
  our sum of the two. "Imported" includes cases from other states through 1994
  and only from other countries from 1995. We show the total only.
- Hepatitis A got a revised case definition in January 2019.
- Diphtheria and paralytic polio have no column in years with no U.S. cases.
  The issue says so in a sentence, and those state-years are zeros on that
  basis (25 disease-years).

**Suppressed, censored or masked values.** A dash is defined in every table as
"No reported cases" and is a zero. `N` (not reportable), `NN`, `U` and blank
cells are not numbers and show as "no data" (108 state cells in the extract, 102 of them among the five diseases shown: mumps 74, measles 11, whooping cough 8,
hepatitis A 7, polio 2, not counting Alaska and Hawaii before statehood; the count includes the New York rows where only one part of the state is printed).

**Reporting areas.** New York City is printed apart from the rest of New York.
The extract adds the two.

**Revisions.** These are final counts, each with a stated cutoff date from
1994 on. They replace every other source for the same disease, state and year.

**Uncertainty.** None published. Reported cases only.

**License and attribution.** Public domain. Credit CDC, National Notifiable
Diseases Surveillance System.

---

## Public Health Service annual tables, 1920 to 1955 (measles, whooping cough, polio)

Added October 13, 2026. Before this, these three diseases before 1956 were sums
of Project Tycho's weekly reports, which ran under the yearly totals.

**Sources (scans on CDC Stacks, saved in `data/raw/bridge/src/`).**

| Years | Publication | Record |
|---|---|---|
| 1920 to 1950 | Vital Statistics-Special Reports, Vol. 37, No. 9 (June 15, 1953), "Reported Incidence of Selected Notifiable Diseases: United States, Each Division and State, 1920-50". Table 15 acute poliomyelitis, Table 17 measles, Table 32 whooping cough (from 1922) | https://stacks.cdc.gov/view/cdc/84017 |
| 1951 | Annual supplement, "Reported Incidence of Notifiable Diseases in the United States, 1951", Table 3 | https://stacks.cdc.gov/view/cdc/51624 |
| 1952 | Morbidity and Mortality Weekly Report, Vol. 1, No. 54, annual supplement, Table 3 | https://stacks.cdc.gov/view/cdc/10892 |
| 1953 | Vol. 2, No. 53, annual supplement, Table 3 | https://stacks.cdc.gov/view/cdc/527 |
| 1954 | Vol. 3, No. 53, annual supplement, Table 3 | https://stacks.cdc.gov/view/cdc/671 |
| 1955 | Vol. 4, No. 53, annual supplement, Table 3 | https://stacks.cdc.gov/view/cdc/799 |

The publisher is the National Office of Vital Statistics, U.S. Public Health
Service. The tables cover the 48 states and the District of Columbia; Alaska
and Hawaii are not in them and stay on the weekly reports (1950 on).

**How the numbers were taken.** Typed from the page images, not parsed. Every
cell as printed, with its PDF page, is in `data/raw/bridge/early_readings.csv`
(6,254 cells: the U.S. row, nine division rows and 49 state rows for 106
disease-years). `scripts/02d_early_annual_tables.py` checks that the states add
to each printed division row and the divisions to the printed U.S. row, and
writes `annual_state_cases_early.csv`. The result per disease-year is in
`checks_early_sums.csv`. All 106 disease-years add exactly and are used (polio 1932 with the editor reading below).

**Two readings.**
- 1920 to 1950: a reader typed each table by eye. Separately, the scan's text
  layer was parsed by position into a machine reading. The two agree on 4,345
  of 4,459 state cells. In the other 114 the machine reading is missing or
  garbled (a column rule read as a digit 1, 8 read as B or S); in each the eye
  reading is the one that makes its division add. Where two or more of those
  fell in the same division and year (20 cases) the cells were looked at again
  on the page image.
- 1951 to 1955: two readers typed the three columns by eye, independently.
  All 885 cells agree.

**Editor reading: polio 1932, New York.** The cell is printed "534", but the
Middle Atlantic row (1,806) and the U.S. row (3,820) add only if it is 334, and
the weekly reports for New York that year sum to 356. Eric accepted 334 on
October 13, 2026. `early_readings.csv` keeps the cell as printed; the script
applies the reading and the row's flag says so.

**Cells where the page is damaged (kept, flagged in the table).** Measles:
Missouri 1930 (hundreds digit blotted), North Carolina 1928 (last digit
overstruck), Florida 1927 (hundreds digit under an ink blot), and the Pacific
division row for 1925. Whooping cough: Missouri 1923 (last digit overstruck).
In each, one digit was settled by the division total.

**Marks.** The 1920-50 report's key: an asterisk is "disease stated not
notifiable", three dashes "data not available", one dash "quantity is zero".
Only single dashes appear in these three tables, 57 state cells in all (polio
41, measles 8, whooping cough 8), nearly all before 1931. They are shown as
zero, as the key says. Some look more like a state that was not yet reporting
the disease (Missouri polio 1920 to 1922, Kentucky polio in seven years from 1921 to 1931), so a
zero in the 1920s should be read with care. Nebraska measles 1955 carries a
footnote, "Includes cases of rubella"; the page's hover and state notes repeat it.

**One printed total disagrees.** Table 1 of the 1951 supplement prints the 1950
U.S. measles total as 319,214. The 1920-50 report and Table 1 of the 1952 to
1955 supplements all print 319,124, which is also what the states add to, and
is the figure used. Found by the independent tie-out of October 13, 2026, which
compared 150 U.S. totals for 1942 to 1955 across the five supplements; the
other 149 agree.

**Polio is all reported polio before 1956.** The 1920-50 table has no
paralytic column. The 1951 to 1955 supplements split paralytic, non-paralytic
and unspecified, but many states put all cases under unspecified (23,808 of
57,879 in 1952), so the "Total" column is used. From 1956 the page shows
paralytic polio.

**Against the weekly sums they replace (1929 to 1955, same states).** By year,
the weekly sums ran from 17.8% under to 0.3% over the tables for measles
(median 5.4% under) and from 13.5% under to 0.8% over for polio (median 3.3%
under); for whooping cough the median was 5.3% under, and in the earliest years
the weekly reports had almost nothing. 432 state-years have a figure now where
the weekly reports had none.

**Population for rates, 1920 to 1928.** Census Bureau intercensal state
estimates, July 1, in thousands (`st2029ts.txt`, released February 1996,
https://www2.census.gov/programs-surveys/popest/tables/1980-1990/state/asrh/st2029ts.txt),
added by `scripts/04_fetch_population_income.py`. BEA's series starts in 1929.

## Vaccination coverage among young children, National Immunization Survey-Child (CDC, `fhky-rtsk`)

Status: file only. The NIS-Child method report still has to be read.

**What it is.** Survey estimates of the share of children vaccinated by a
given age, by vaccine and dose, for the nation, states and some cities. Each
row has an estimate, a 95% confidence interval and a sample size.

**Where it comes from.** `https://data.cdc.gov/api/v3/views/fhky-rtsk/export.csv`, 13 MB.

**Coverage.** Children born 2011 to 2022 (single birth years and two-year
pooled groups). Vaccines include 1+ dose MMR, DTaP (1+ to 4+ doses), polio
(1+ to 3+), hepatitis A (1+, 2+). By age 13, 19, 24 and 35 months.
**This file does not go back to the mid-1990s.** The earlier state estimates
(survey years 1995 on) were published as yearly tables in a different layout,
by survey year instead of birth year. They are a separate series, described
in "State NIS estimates by survey year, 1995 to 2017" below, and the page
never joins the two into one line: the charts leave a gap between them.

**Changes over time.** In 2019 CDC changed from reporting by survey year
(children 19 to 35 months old at interview) to birth year (coverage by age 24
months). The survey frame also changed: landline only through 2010, landline
plus cell 2011 to 2017, cell only from 2018.

**Suppressed, censored or masked values.** Estimates with a wide interval or
small sample are flagged or withheld (codes to be confirmed in the method
report).

**Uncertainty.** A state's sample is a few hundred children a year. Ohio's
single-year MMR samples are 207 to 292, with intervals about 6 points either
side. A one-year move of 3 or 4 points in one state is inside the noise. The
viz uses the single birth years (the pooled two-year groups are not used), draws
the survey's 95% range as a band around the toddler line of the state in view,
and gives the range and sample size on hover.

**License and attribution.** Public domain. Credit CDC, National Immunization
Survey-Child (ChildVaxView).

---

## Vaccination coverage and exemptions among kindergartners (CDC, `ijqb-a7ye`)

Status: file only. The SchoolVaxView method notes still have to be read.

**What it is.** Each state's own count or survey of kindergartners meeting the
school vaccine requirement, by vaccine, plus exemption rates. Reported by the
states to CDC.

**Where it comes from.** `https://data.cdc.gov/api/v3/views/ijqb-a7ye/export.csv`.

**Coverage.** School years 2009-10 to 2025-26. Vaccines: MMR, DTP/DTaP/DT,
polio, hepatitis B, varicella. Some state-years are blank (Ohio 2010-11).

**Changes over time and known quirks.** This is not one survey. Each state
uses its own method, shown in `Survey Type` (census, sample, voluntary
response) with `Percent Surveyed` beside it, and methods change from year to
year within a state. What counts as "covered" follows each state's own school
requirement, so the number of doses differs between states. Comparing two
states is weaker than comparing one state with itself over time. Footnote
marks in `Footnotes` carry these differences. Their meanings are in the
dataset's own description on data.cdc.gov ("Footnotes For Kindergartner
Vaccination Coverage"): ≥ or >= a lower bound (shown as "at least"); ‡ doses
counted regardless of the recommended age and spacing, so the figure may be
higher than valid doses; § some special types of schools left out; ¶ public
schools only; † coverage from a sample; ‡‡ kindergarten and 1st grade; ** may
include preschool; * percent surveyed may be under the 100% shown. The page
spells these out in the hover (decoded in `07_build_vaccination.py`). Some
cells, all in 2025-26, carry a mark that is unreadable in CDC's file
(U+FFFD); the hover says so. One more mark, "||", appears only on
Pennsylvania's polio figure for 2012-13. CDC's key defines it as "Pertussis was
not required in PA until 2017-18", so it looks misplaced in CDC's own file; the
hover quotes CDC's wording rather than guessing what was meant (added November
11, 2026, after the independent check).

**Uncertainty.** None published. A census with 95% surveyed is solid; a
voluntary response with 30% surveyed is not. The viz shows the survey type
and percent surveyed on hover.

**License and attribution.** Public domain. Credit CDC, SchoolVaxView.

---

**On the page (added November 11, 2026): reported cases each year.** A bar
chart beside the map shows the chosen disease's reported cases each year,
1920 to 2026, for the U.S. (the same sum of reporting states as the U.S. row)
or, on a state's page, for that state. It uses a log scale so the 1940s and
recent years both show; a year counted as zero gets a short mark on the floor
and a year with no count gets no bar. Faded bars are incomplete or provisional,
as on the map.

**On the page (added October 13, 2026): measles vaccination against the 95% level, and ranked states.**
The map shows one disease at a time (chosen with buttons; measles by
default). Each state tile is split corner to corner (changed October 21, 2026).
The top-left half is the state's kindergarten estimate for that disease's
vaccine (MMR for measles and mumps, DTaP for whooping cough, polio vaccine for
polio) for the school year ending in the selected year, in three steps: 95% or
more green, 90% to under 95% amber, under 90% red. CDC's kindergarten file has
no hepatitis A vaccine, so for hepatitis A that half is blank. The
bottom-right half is reported cases per 100,000 residents that year: more than
1 red, 0.1 to 1 amber (both ends included), under 0.1 green, computed from the
unrounded rate. Mike Kinch set these case cutoffs for measles; the same cutoffs
are used for the other four diseases until he reviews them. They are not
official levels. White means no figure. The figures on each tile are gray. The 95% level is the
national Healthy People 2030 target for kindergarten MMR coverage. A bar chart
counts the states below 95% and below 90% in each school year from 2009-10.
The number of states with a figure changes by year (43 to 51), so the chart
gives counts, and the line under it says how many states reported. For
2024-25, 39 of 49 states with a figure were below 95% and 15 were below 90%
(Montana and West Virginia have no figure); for 2019-20 it was 28 of 48 and 3.
There are no state figures for 2010-11. CDC's file marks some
states' estimates in its Footnotes column, as "≥" for 2009-10 to 2019-20 and
">=" from 2020-21 (six states for MMR in 2024-25:
Florida, Georgia, Iowa, Mississippi, New Hampshire and New Jersey). The page
treats that as a lower bound, shows the figure with a "≥" or "at least", and
says how many of the states below each level carry the mark (2024-25: 5 of the
39 below 95%, and 4 of the 15 below 90%). The dataset's own notes do not define
the mark; CDC's yearly kindergarten reports describe such figures as lower
bounds because the state reported children up to date on all required vaccines
at once. The MMWR table notes confirm it: "Estimates based on a completed
vaccination series (i.e., not vaccine specific) use the '≥' symbol"
(https://www.cdc.gov/mmwr/volumes/70/wr/mm7003a2.htm, checked by the October 14,
2026 tie-out). Each state page's chart runs to the latest school year in CDC's
file (2025-26), one year past the map's last year of case counts.
This is coverage in one age group as states reported it, by a count of all
schools in some states and a sample in others. It is not a measure of immunity
in the whole population. The "States ranked" panel under the map orders the
states, highest or lowest first, by kindergarten coverage for the MMR, DTaP or
polio vaccine, or by reported cases per 100,000 for any of the five diseases,
for the selected year. The table under the map ("Show the numbers for this year
as a table") can be ranked the same way by clicking a column heading, and for
2009-10 on it carries a kindergarten coverage column beside each disease whose
vaccine has one (MMR beside measles, DTaP beside whooping cough, polio). Each
state page has a chart of that state's kindergarten MMR coverage for every
school year from 2009-10, against 95% and the U.S. figure CDC reports, with the
state's reported measles cases under each year.

## State population and personal income, table SAINC1 (Bureau of Economic Analysis)

Status: file and footnotes read. BEA's regional methodology paper still to read.

**What it is.** For each state and year: total personal income, population, and
personal income per resident. Population is the Census Bureau's midyear
estimate, which BEA republishes.

**Where it comes from.** `https://apps.bea.gov/regional/zip/SAINC.zip`, file
`SAINC1__ALL_AREAS_1929_2025.csv`. No key needed for the bulk file. The file ends with 2025;
the map carries 2025 population into 2026 for 2026 rates only, and the state
page labels that figure as the 2025 estimate.

**Version and vintage.** Last updated September 30, 2026, with revised
statistics for 2009 to 2025.

**Coverage.** 1929 to 2025, 50 states and DC. Alaska and Hawaii have no figures
before 1950, so they have no rate before 1950 on the page.

**Changes over time.** Population for census years and the years between is
revised after each census (intercensal estimates). The latest years are
postcensal estimates and will be revised.

**Missing data.** `(NA)` is not available, `(NM)` not meaningful. Both become
empty, never zero.

**Units and rounding.** Persons; dollars per person in current dollars, **not
adjusted for inflation**. The page says so next to the figure. A dollar figure
from 1950 cannot be compared with one from 2020 without a price index, and we
do not show one adjusted series yet.

**Uncertainty.** None published. Early-year state populations are estimates
between censuses.

**License and attribution.** Public domain. Credit U.S. Bureau of Economic
Analysis and U.S. Census Bureau.

---

## County-level MMR vaccination rates (Johns Hopkins, Dong et al.)

Status: files and README read. The JAMA paper's methods (doi:10.1001/jama.2025.8952) still to read.

**What it is.** The share of children with 2 MMR doses by county and school
year, gathered by the authors from each state's health department.

**Where it comes from.** `github.com/enshengdong/MMR_data`, files
`mmr_data_us_counties_v2.csv` (the rates) and `mmr_data_sources_v2.csv` (per
state: years, unit, age group, origin, link). The two file names read as if
swapped; the contents are as described here.

**Version and vintage.** v2, repository last changed September 28, 2026.

**Coverage.** School years 2017-18 to 2024-25. 16,380 county-years in 45
states. Counties with a figure grow from 982 (18 states) in 2017-18 to 2,712
(44 states) in 2024-25, so an early year's map is mostly empty and that is a
fact about publication, not about vaccination. Alaska reports by health region
(7 rows, not mappable to counties, left out). Five states have no county figure.
Connecticut switched from its 8 counties to 9 planning regions in 2024-25; the
county shapes do not carry the regions, so the 2025 map of Connecticut is blank
and the page says so and gives the range of the nine regional figures.
272 values in the Johns Hopkins file carry an asterisk (Utah 2017-18, Missouri
2019-20, Louisiana 2020-21 and 2021-22). The file's notes say an asterisk marks
a figure "not comparable to later 2-dose MMR data due to the differing
methodology", so those values are left out on purpose and show as no figure.
Wisconsin's county figures are capped at 95% by the state. The Johns Hopkins
note says Wisconsin moved from registry data to school survey data and that
"previous year data was updated according to the new data provided", so the
whole series comes from the new source.

**Changes over time and known quirks.** Not one survey. 40 states report
kindergartners, 4 report K-12, 1 pre-K to 12, 1 a registry of 5 to 6 year
olds. Four states publish by school and the authors rolled these up to
counties. One state's requirement and counting rule differs from the next.
Compare a county with itself over time or with its own state, not across
state lines.

**Units and rounding.** Percent, kept to six decimals, so the map's steps are
picked from the share as published (a county at 94.96% is under 95%) and the
page rounds only once, half up. It shows one decimal, or two where one decimal
would put a county in the next step (28 county-years with the steps used
since October 21, 2026; 33 with the earlier four steps, which before October
14, 2026 were drawn one step too high because the share was rounded first).
Since October 21, 2026 the county map uses the national map's three steps and
colors (95% or more green, 90% to under 95% amber, under 90% red; it had four
gray steps with a break at 85%). Measles case circles are dark red so they
stand apart from the red step.

**Suppressed values.** Small counties are withheld by some states; these are
simply absent.

**Uncertainty.** None published.

**License and attribution.** **No license file in the repository.** The data is
public and tied to a JAMA paper. The README of the authors' repository and of
its copy at github.com/CSSEGISandData/MMR_data asks users to cite the JAMA
article and gives no other terms; the page cites it. Eric decided on October
15, 2026 to use the data with that citation and to tell the senior author how
it is used, rather than ask permission. Cite: Dong E, Saiyed S,
Nearchou A, Okura Y, Gardner LM. Trends in County-Level MMR Vaccination
Coverage in Children in the United States. JAMA. 2025.


**After the file's last school year (added November 11, 2026).** The file ends
with 2024-25. For a later year (2026) the state page colors the counties with
the state's latest year in the file and says so in the caption ("the latest
available, none yet for 2025-26") and in the hover. The measles circles stay on
their own year. Earlier years show only their own figures.

---

## County measles cases, 2025 on (Johns Hopkins Measles Tracking Team)

Status: file and README read.

**What it is.** Lab-confirmed measles cases by county and report date, compiled
from state and county health departments and verified news reports.

**Where it comes from.** `github.com/CSSEGISandData/measles_data`, file
`measles_county_all_updates.csv`. Updated Fridays; pulled November 11, 2026,
with data through November 6, 2026 (first pull: through September 25, 2026;
2025 values unchanged). The state page says "through November 6, 2026" for
2026.

**Coverage.** January 2025 on. Only counties with at least one case. The build
sums by calendar year of the report date; the page shows 2025 and 2026 (2026
through the last report date, labeled as such). Rows that are not one county
("Unknown County, X", rows with no county code, and health regions such as
"Region 1, Louisiana") are filed under their own state's key, from the state
named in the row: the tracker gives some of them a real county's code
(Oklahoma's unknown cases, Louisiana's Region 1 under Orleans Parish) or
another state's code (Maryland's unknown cases carry 23, Maine's).

**Health regions.** Some states report cases for a health district or region,
not a county. `data/regions.json` lists each region the tracker names whose
counties are published by the state health department, with the counties'
FIPS codes and the source: Utah's five health districts, Virginia's five
health planning regions (VDH locality table), Iowa's HHS Districts 3 to 7
(Iowa HHS district map, April 30, 2026), Tennessee's East Tennessee,
Mid-Cumberland and Upper Cumberland regions, Louisiana's Regions 1 and 9,
Minnesota's Twin Cities Metro Area (seven counties), Georgia's Coastal Health
District, and Alabama's Northern Public Health District (the tracker's "North,
Alabama"). The state page draws each region's cases as one circle with a dashed
ring at the middle of its counties' centers, and its hover box names the
region, its counties and its count. Tennessee's Memphis-Shelby and
Nashville-Davidson regions are one county each and are drawn as those counties.
Rows the map cannot place (unknown county, and four region names with no
official county list: Iowa's 2025 "Central", "Eastern" and "Western",
Illinois's "Metro East", and "Kansas City, Missouri", a city that spans parts
of four counties) are counted, and the state page states how many cases that
year are not drawn. The build checks that county, region and not-placed cases
add to the tracker total. For years before 2025,
with measles chosen, the state page says that county counts start in 2025 and
earlier years show state totals only, so a map with no circles is not read as
a year with no cases.

**Known quirks.** Dates are report dates, not illness dates. Kansas withholds
counts under five by county, Oklahoma gives no county, and several states report
some cases by region (see Health regions). The tracker files Oklahoma's 17
unknown-county cases in 2025 under Oklahoma County's code; the build moves them
to the not-placed rows. The 2025 county sum (2,286) is close to but not the same as CDC's
provisional state sum for 2025 (2,026 in our weekly extract); the two are
different compilations and neither is final.

**Revisions.** Earlier dates are revised as investigations finish.

**License and attribution.** CC BY 4.0. Cite "JHU Measles Tracking Team Data
Repository at Johns Hopkins University".

---

## State NIS estimates by survey year, 1995 to 2017, and national surveys before 1995

Status: read. Full notes, with each definition change quoted from its source,
are in `data/raw/vax_history/NOTES.md`; rebuilt by `scripts/04b_fetch_vax_history.py`.

**What it is.** (1) CDC's yearly table of vaccination coverage among children
19 to 35 months by state, from the National Immunization Survey, with 95%
intervals. (2) National-only figures before that: the U.S. Immunization Survey
(1959 to 1985, children 1 to 4) and the National Health Interview Survey (1991
to 1994). (3) The year each vaccine was first licensed.

**Where it comes from.** 1995 to 2014: CDC's "coverage by state" workbooks,
which survive only as Internet Archive captures of the original cdc.gov files
(2000 is still on CDC's server). 2015 to 2017: tables in each year's survey
user's guide and MMWR. Before 1995: Simpson, Ezzati-Rice and Zell, "Forty years
and four surveys", Am J Prev Med 2001, Table 1, **from a copy on a personal
website, not the publisher**, and Health, United States 1995. Licensure years:
CDC Pink Book chapters and MMWR.

**Coverage.** MMR 1+, DTP/DTaP 4+ and polio 3+ for all 51 areas in every year
1995 to 2017. Hepatitis A 2+ from 2008 (no state figures for 2016). No national
figure exists for 1986 to 1990. **No state figure exists before 1995.**

**Changes over time.**
- From 2019 CDC reports by birth year and by age 24 months instead of by survey
  year. The two are different measures. Hepatitis A is measured by age 35
  months, the other vaccines by age 24 months. The page ends the survey-year line at
  2017 and starts the birth-year line with children born in 2016, drawn at the
  year they reach the age measured, with a gap between.
- Phone sample: landline only through 2010, landline and cell from 2011, cell
  only from 2018. CDC says 2012 on is not directly comparable with earlier years.
- "DTP" through 2005, "DTaP" from 2006; both count DTP, DTaP and DT doses.
- The pre-1995 surveys count 3+ DTP doses, not 4+, and took the parent's word
  without checking records. The authors say this understated coverage, by as
  much as 23%. A "don't know" answer added in 1976 breaks the series there.

**Checks run.** Two CDC workbooks per year, 4,316 cells, none differ. U.S. row
against MMWR 2004 to 2017, 66 cells, none differ. Pre-1995 figures confirmed
against Health, United States for 1970 to 1976 and 1983 to 1985; **1959 to 1969
and 1977 to 1982 have no second source.**

**Known quirks.** 1970 polio is 65.9 in two sources and 77.5 in a third; 65.9
is used. Polio drops from 87.6 (1964) to 73.9 (1965) as printed.

**Uncertainty.** A state's 95% interval is typically 3 to 5 points either
side. CDC calls intervals wider than 10 points possibly unreliable.

**License and attribution.** CDC material is public domain. The Simpson table
is a journal article; we use the numbers with citation.

---

## State indicators and party control

Status: read. One section per series, in the full template, is in
`data/raw/kpi/NOTES.md`; rebuilt by `scripts/08b_fetch_kpis.py`.

| Shown on the page | Source | Years | Trap |
|---|---|---|---|
| Median household income, 2025 dollars | Census CPS table H-8 | 1984 to 2025 | 2013 and 2017 printed twice after survey changes; we use the version that matches later years |
| Poverty rate | Census CPS historical table 19 | 1980 to 2025 | same doubled years; one state's two 2013 figures differ by 7 points, mostly sampling noise |
| Bachelor's degree or more, 25 and older | Decennial census 1940 to 2000; ACS 1-year 2005 to 2024 | census years, then yearly | no 2020 ACS; different surveys |
| Without health insurance | CPS 1987 to 2007 (two series), ACS 2008 to 2024 | 1987 to 2024 | three surveys, not spliced; ACS and CPS differ by up to 5 points in the same year |
| Share of jobs: manufacturing, government, farming | BEA SAEMP25 | 1969 to 2022 | table discontinued in 2024; industry classes change in 2001 |
| Party control | Klarner 1937 to 2011; Ballotpedia 2012 on | 1937 to 2025 | change of source and of definition at 2012 |

Built but not shown: unemployment rate (BLS, 1976 on), current-dollar income.

**Party control.** One field per state-year: Democratic, Republican, Divided,
or Nonpartisan legislature (Nebraska throughout; Minnesota 1937 to 1974). The
two sources agree on all but 10 of 1,000 state-years in their 1992 to 2011
overlap. They define a split chamber differently (no seat majority in one,
ties and coalitions in the other). Ballotpedia is cited on the page; Eric
decided on October 15, 2026 not to seek separate permission. This is shown as a fact about the year and nothing
on the page relates it to disease or vaccination.

**Uncertainty.** Survey figures for small states carry wide margins; the
publisher's standard errors are kept in the extract's `note` column.

---

## Milestones

`data/milestones_national.json` and `data/milestones_pilot_states.json`. Not a
dataset from one publisher. Each entry has a URL that was fetched, a headline
copied from that page, and the date checked. Method and the list of events
wanted but not verified are in `data/MILESTONES_NOTES.md`.
