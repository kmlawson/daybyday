# Day by Day
## East Asian Periodicals on the Internet Archive, 1840–1980

[Download the complete index and data](https://github.com/kmlawson/daybyday/archive/refs/heads/main.zip) · [Download the publication list](https://raw.githubusercontent.com/kmlawson/daybyday/main/csv/publications.csv) · [Browse CSV files by year](csv/)

This snapshot indexes 2,971,831 records across 2,066 publications. It includes East Asian periodicals, Singapore titles and selected publications from around the world. The only issue sources outside the Internet Archive are [Five Korean Colonial Period Periodicals](https://yeoksayeou.github.io/) and [Chinese Periodical Translation Project](https://baokan.pages.dev/). Their English translations are machine-generated, may be incomplete and should be checked against originals. Some Shenbao scans were dated by matching issue identifiers to Baokan headings. Some scans may require an account or have access restrictions.

[Links shared by Moss on Stone](docs/moss.md) · [Issues without a known day](csv/undated.csv)

[Shenbao scans still missing a day](docs/still-missing-shenbao.csv) lists the known month and edition of each unresolved scan. Full dates in Internet Archive titles take precedence over conflicting Baokan dates.

The undated CSV preserves individual scan links separately from calendar totals. Issues with a known year but no month or day are listed under that year.

[Browse the editable theme lists](docs/themes/README.md)

### Browse offline

Extract the complete download and open `index.html` in a browser. Keep `custom.html`, `data/` and `runs/` next to it. Browsing uses local files. Opening scans and external resources requires an internet connection.

### Issue files

Keep both data directories on the server. Upload new files before replacing the HTML. The filenames contain content hashes, so unchanged files can stay cached.

- `data/` contains five-year blocks for the calendar and one compact `stream.*.js` file for the vertical issue timeline. Open `index.html#?timeline=1&stream=10` to start with East Asia. Annual totals are built in. Finer zoom levels share one local file across all regions and years. A longer-running issue appears once per applicable period, so summing daily counts will overstate unique issues.
- `runs/` contains complete publication runs for custom lists. A title larger than 16 KiB gets its own file. Smaller titles share up to 16 KiB of payload with at most 32 titles per file. Bundles stored in the catalog need no extra file.
- The custom page requests at most four run files at a time and reuses each file across years. If a year needs more than 32 additional files, or a run file fails to load, it uses the corresponding calendar block.

### Custom lists

Open **Publications** and turn on **Custom List**. Check titles across searches, filters, and themes. Choose **Build Custom List Page** to browse the selected records by date, publication, country, continent, or city. In a geographic group, turn off **Group by date** for individual publication runs.

Calendar view places abbreviated links on their weekdays and month-only records above each grid. Use the eye buttons to hide publications without removing them. The year map and date navigation cover the filtered chronology. The date range, view, visibility settings and folding mode are saved in the link.

The initial view and each **Load More** batch contain up to 15,000 records. A batch ends at a year boundary when possible, or within a very busy year at a date boundary. Jumping ahead loads the required batches.

**Download** exports all matching records in date order, including years beyond the current batch. Choose HTML for a standalone linked list, CSV for data analysis, or PDF for a paginated copy with clickable links. Opening the scans still requires a connection.

Use **Order, names & colors** to change the order, rename titles, or highlight up to ten of them. Groups follow their first selected title. **Edit selection** returns to the directory with these settings intact. Use **Copy link** after making changes. Anyone with the link can see the custom names. Local file links work on that computer. To share with others, copy a link from a hosted copy.

The list uses stable publication IDs and a single URL-safe binary parameter. The custom page loads publication runs as needed. The main calendar still uses five-year files. Bundles are filed under their starting year. A publication associated with multiple cities appears in each city group.

### Work with the data

Download [publications.csv](csv/publications.csv) and the desired five-year files under [csv/](csv/). The final file covers 1980 alone. Decompress each `.csv.gz` with a gzip utility such as 7-Zip or read it directly with Python. CSV files use UTF-8 with a byte order mark. Import dates as text to preserve partial dates.

Join the files using **publication_id**. The publication table gives the title, alternate names, location, region, language, section, frequency, first and last indexed years, and record count. Section 1 includes English and other European-language titles about East Asia, section 2 includes East Asian languages, and section 3 covers other publications.

| Record field | Meaning |
| --- | --- |
| publication_id | Key in the publication table |
| date | Indexed day, month or year, or the first month of a bundle |
| end_month | Last month of a bundle or combined issue when available |
| type | `issue` or `bundle` |
| archive_key | Blank for issues available only from external readers. Otherwise a local record key that may include a page or file reference |
| url | Primary link to an Archive item, page or file, the Yeoksayeou Korean original, or the Baokan translation when no scan is indexed |
| translation_url | Link to a translation when available |
| alternate_urls | Space-separated links to additional copies, when available |
| note | Coverage details, estimated half-month or other qualifications |

A weekly issue appears once in the CSV even if the browser displays it throughout the week. Bundles appear in the file for their starting year. A range can contain gaps, and a separately scanned issue may also appear inside a bundle. Record counts therefore do not measure unique historical issues. Dates and frequencies can be approximate. Check the original scans when citing them.

### Example

This prints Shanghai publications with a record dated 9 October 1899. It uses the Python standard library.

```python
import csv
import gzip

with open("csv/publications.csv", encoding="utf-8-sig", newline="") as f:
    titles = {r["publication_id"]: r["title"] for r in csv.DictReader(f)
              if "Shanghai" in r["location"]}

with gzip.open("csv/1895-1899.csv.gz", "rt", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        if row["date"] == "1899-10-09" and row["publication_id"] in titles:
            print(titles[row["publication_id"]], row["url"])
```

Run `python3 export.py` with Python 3.10 or newer to regenerate the CSV files from the included site. The exporter checks file hashes and publication counts by year. It makes no network requests.

## Expanding the date range

Retain the original URLs and available years of publications excluded by the date limits in [the deferred sources list](docs/out-of-range.md). Recheck these sources whenever the range changes.

[Bundle audit](docs/covered-bundles.csv) lists volumes omitted because individual issues cover the run.
