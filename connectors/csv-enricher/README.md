# CSV Enricher Connector

Joins uploaded CSV drops with the customer dimension table.

## Configuration

| Setting | Required | Description |
| --- | --- | --- |
| `source_uri` | yes | Upstream endpoint or topic to read from. |
| `batch_size` | no | Rows per micro-batch (default `500`). |
| `retry_policy` | no | One of `none`, `linear`, `exponential` (default `exponential`). |

## Local checks

Run `pytest connectors/csv-enricher/tests` before opening a pull request.
