# BOARD

| id | owner | task | deps | status | verify |
|----|-------|------|------|--------|--------|
| B0 | Agent0 | Scaffold repo, contracts, fixture | none | doing | `make lint` |
| B1 | Agent1 | Streaming parse of XML into link events | B0 | todo | `pytest tests/test_ingest.py` |
| B2 | Agent9 | CI, lockfiles | B0 | todo | `make lint` |
| B3 | Agent7 | Web shell | B0 | todo | npm run build |

## Contract versions
C1 1.0, C2 1.0, C3 1.0, C4 1.0
