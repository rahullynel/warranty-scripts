# warranty-checker

Fetch and normalize warranty/support data for hardware assets. Point it at your asset list, get structured data back.

## What it does

- Takes asset info (serial numbers, asset IDs, hostnames)
- Queries warranty/support data sources
- Returns normalized JSON or CSV output
- Repeatable, works in containers

Works great for checking warranty status across fleets, tracking support contract terms, or feeding into asset management systems.

## Quick start

### Docker

```bash
docker build -t warranty-checker .
docker run warranty-checker --input assets.csv --format json
```

### Local

```bash
pip install -r requirements.txt
python warranty.py --input assets.csv --format json
```

## Input format

CSV with asset info. Minimal columns:

```
serial,hostname,asset_id
ABC123,server-01,ASSET-4521
XYZ789,server-02,ASSET-4522
```

Or pass one at a time:
```bash
python warranty.py --serial ABC123 --format json
```

## Output

Returns JSON or CSV with warranty details:

```json
{
  "serial": "ABC123",
  "hostname": "server-01",
  "asset_id": "ASSET-4521",
  "warranty_status": "under warranty",
  "warranty_end": "2027-03-15",
  "support_level": "4-hour response",
  "coverage": "parts and labor"
}
```

## Options

```
--input FILE        CSV file with assets (optional, else use --serial)
--serial SERIAL     Single serial number lookup
--output FILE       Write to file instead of stdout
--format FORMAT     json or csv (default: json)
--source SOURCE     Data source to query (default: built-in)
```

## Extensibility

Want to add a new data source? Add it in `lib/collector.py` and reference it with `--source`. The parser handles normalization.

## Environment variables

- `WARRANTY_DATA_PATH` - path to local warranty database if using file-based source
- `WARRANTY_API_KEY` - credentials if using external API

## Development

```bash
pip install -r requirements.txt
python warranty.py --help
```

Run tests (if you add them):
```bash
pytest
```

## License

Internal use. Adjust as needed if publishing.
