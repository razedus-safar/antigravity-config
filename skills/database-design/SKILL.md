---
name: database-design
description: "Relational database architecture, zero-downtime migrations, indexing, and SQL query optimization engine. Use when designing normalized schemas, writing SQL/ORM migrations, choosing indexes, or diagnosing EXPLAIN (ANALYZE, BUFFERS) plans. Do NOT use for REST API contracts or frontend UI state."
---

# Relational Database Architecture & PostgreSQL Master Skill

Production guidelines for relational schema modeling, zero-downtime SQL migrations, index selection, constraint enforcement, and query plan tuning.

## Core Capabilities
- **Schema Normalization & Keys (PostgreSQL 13–18):** 3NF modeling, `TIMESTAMPTZ` everywhere, explicit FK cascades (`ON DELETE RESTRICT/CASCADE`), built-in `gen_random_uuid()` (PG 13+, no `uuid-ossp` extension needed) or time-ordered native **`uuidv7()` (PG 18 / RFC 9562)** to preserve B-tree insert locality, plus `WITHOUT OVERLAPS` temporal uniqueness in PG 18.
- **High-Performance Indexing:**
  - **B-tree:** Default for equality, range, and sort-aligned composite keys (`(tenant_id, created_at DESC)`).
  - **GIN (`jsonb_path_ops` / arrays / `tsvector`):** JSONB containment (`@>`), tags, and full-text search.
  - **BRIN:** Large append-only monotonic time-series/log tables.
  - **Partial / Expression Indexes:** Active subsets (`WHERE deleted_at IS NULL`) and normalized lookups (`lower(email)`).
- **Query Plan Triage:** Inspect `EXPLAIN (ANALYZE, BUFFERS, VERBOSE)` to fix `Seq Scan`, stale planner stats (`ANALYZE`), external disk sorts, or missing composite key order.
- **Zero-Downtime DDL:** Additive-first changes, `CREATE INDEX CONCURRENTLY`, expand-and-contract backfills, and batched updates.

## Production PostgreSQL Table Schema Template

```sql
-- PG 13–17: gen_random_uuid() is built in (no uuid-ossp extension required).
-- PG 18+: replace gen_random_uuid() with native uuidv7() for index-friendly ordering.
CREATE TABLE organizations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    slug VARCHAR(64) NOT NULL,
    name VARCHAR(255) NOT NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    deleted_at TIMESTAMPTZ,

    CONSTRAINT chk_organizations_slug_format CHECK (slug ~ '^[a-z0-9-]+$')
);

-- Fast lookup for non-deleted records
CREATE UNIQUE INDEX idx_organizations_active_slug
    ON organizations (slug)
    WHERE deleted_at IS NULL;

-- Fast JSONB containment search
CREATE INDEX idx_organizations_metadata_gin
    ON organizations USING gin (metadata jsonb_path_ops);
```

---

## Reference Guides & Plugin Pairing
- [PostgreSQL Indexing & EXPLAIN ANALYZE Guide](./references/indexing-and-explain.md)
- [Zero-Downtime SQL Migrations & DDL Patterns](./references/migrations-and-ddl.md)
- [Supabase & Modern PostgreSQL Development Patterns](./references/supabase-and-postgres-patterns.md)
- *Plugin Pairing:* For Supabase RLS policies, edge migrations, and live Postgres tuning, pair with the active `supabase` and `supabase-postgres-best-practices` skills.
- *Boundaries:* Do NOT use for REST/OpenAPI envelopes (`api-design`) or React/UI state (`vercel-react-best-practices`).

## Output Contract
Deliver strictly in order:
1. **Entity & Constraint Schema** (tables, PKs, FK cascades, `timestamptz`, check/partial unique constraints).
2. **Migration & Rollback Plan** (forward DDL, `CONCURRENTLY`/expand-contract order, batched backfill, tested rollback).
3. **Index Strategy & Query Evidence** (justified B-tree/GIN/BRIN/partial indexes + before/after `EXPLAIN (ANALYZE, BUFFERS)`).

