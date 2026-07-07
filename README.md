# DTE Outage Map Scraper & Analyzer

## Overview

This project collects and analyzes power outage data from DTE Energy's public outage map infrastructure.

The script is designed to:

- Discover outage map tiles from DTE's public data source
- Download outage JSON data
- Decode outage geometry and metadata
- Export outage records to CSV
- Analyze outage patterns and geographic distribution
- Generate visualizations using GeoPandas and Contextily

## Features

- Scrapes outage map data from DTE's public outage service
- Decodes geographic data using Polyline
- Converts outage locations into geospatial formats
- Exports outage data for reporting and analysis
- Creates maps using GeoPandas and Contextily basemaps
- Supports configurable tile depth and request throttling

## Requirements

Python 3.9+

### Dependencies

```bash
pip install requests pandas polyline geopandas contextily matplotlib
```

## Configuration

The following variables can be adjusted near the top of the script:

```python
FILE_TITLE = "03022320"
MAX_DEPTH = 3
REQUEST_DELAY = 0.2
```

| Variable | Description |
|-----------|-------------|
| `FILE_TITLE` | Identifier for the outage data snapshot |
| `MAX_DEPTH` | Depth of tile generation for scraping |
| `REQUEST_DELAY` | Delay between requests in seconds |

## Project Structure

```text
.
├── main.py
├── dte_outages.csv
└── README.md
```

## Usage

### 1. Scrape Outage Data

Enable the scraping function in `main()`:

```python
def main():
    print("Begin scraping")
    scrape_outages()
```

Then run:

```bash
python main.py
```

This will collect outage data and save it to a CSV file.

### 2. Analyze Existing Outage Data

To analyze previously collected outage data:

```python
def main():
    print("Begin analysis")
    analyze_outages()
```

Run:

```bash
python main.py
```

The script will load:

```text
dte_outages.csv
```

and generate any configured analysis outputs and maps.

## Data Source

This project accesses publicly available outage map data served through DTE's outage mapping infrastructure.

The data source URL structure is based on publicly accessible JSON tile endpoints.

## Output

Typical outputs may include:

- Outage records CSV
- Geographic outage layers
- Static maps
- Summary statistics

## Reporting Applications

This project can be useful for:

- Tracking major outage events
- Comparing outage impacts by geography
- Identifying communities with repeated outages
- Supporting journalism and public-interest reporting
- Monitoring restoration progress during severe weather events

## Notes

- Respect source systems by using reasonable request delays.
- The outage map structure may change over time, requiring updates to the scraper.
- Some outage data may be refreshed or removed by the provider.

## License

This project is provided for research, analysis, and journalistic purposes. Users are responsible for ensuring compliance with all applicable terms of use and data access policies.
