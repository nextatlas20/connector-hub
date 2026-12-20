# connector-hub

Monorepo for the Meridian data platform connectors.

## Layout

```
connectors/<slug>/          one connector package per directory
governance/maintainers.json people currently allowed to own a connector
release/                    generated release indexes (one file per review)
```

Connector proposals arrive as pull requests that add a directory under
`connectors/`. Packaging rules for a review are announced with the review itself;
`governance/maintainers.json` is the authoritative list of active owners.
