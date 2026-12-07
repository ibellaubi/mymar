# Migration status — 7 December 2026

Status: foundation only; no production deployment or database migration performed.

## Verified source

Baseline commit: `1359ebf18bf9c53752d3ac9cd478ac29de9c563c`.
The complete Git tree contains seven static files and README.md. There is no
application source, database schema, data export, backend or auth implementation.
The README explicitly identifies this repository as a shortcut with no project data.
The root links to Claude artifact `2EsBDVj34RXt9ZrP1BPatD#today`; the legacy
photos page redirects to `#capture`. Standalone PWA launches redirect to Claude.
Both HTML pages intentionally use `noindex`; preserve that behavior.

The artifact's public reference view exposes Today, Zones, 3D boat, Task board,
Schedule, Logistics, Hours, Finance, Meetings, Issues & variations, Documents,
Photos and Team. It displays “Offline · reference data only” and requests login
to see artifact data. Zero counters in that view are not evidence of empty data.
Export is disabled in this unauthenticated view.

## Prepared hosting foundation

Vercel builds with `sh scripts/build.sh` into `public`. Only the seven existing
assets are copied, byte for byte. There are no package dependencies, application
servers, functions or database costs associated with this shortcut.
The `/mymar/` prefix is rewritten for compatibility on a future Vercel origin.
The old github.io origin cannot be transferred to Vercel; existing installations
remain tied to it until a separate transition is implemented and verified.

Headers restrict scripts to the two existing inline script hashes, disable
framing, prevent MIME sniffing and require cache revalidation. Inline styles
remain allowed to preserve the original UI. No offline or authenticated data
cache is added. Header enforcement and route handling still need a Vercel preview
test. The current Claude authentication boundary remains unchanged.

Local verification:

```sh
sh scripts/build.sh
python3 scripts/verify.py
```

## Required inputs before full migration

- Export the complete Claude application source and all persisted records,
  uploaded documents and photos, including IDs, timestamps and relationships.
- Identify every storage scope: shared project data, user-specific artifact data,
  browser-local data, external systems and any unpublished source revisions.
- Supabase is connected; its project list is empty. Vercel is not connected.
  Identify the intended Vercel team and Supabase organization for provisioning.
- Establish actual users, project membership, current permissions and integrations.
  No roles, grants, SQL tables or access to financial records can be inferred safely
  from visible navigation labels.

## Cutover acceptance gates (all pending)

1. Inventory source flows, integrations, URLs, auth, data volumes and file hashes.
   Preserve an immutable original export and manifest. Agree a write-freeze or
   incremental change capture procedure before copying mutable data.
2. Derive a PostgreSQL schema from real source data. Keep stable legacy IDs and
   source payloads for reconciliation. Use versioned, additive migrations and an
   idempotent importer with a dry run and explicit conflict reporting.
3. Implement Supabase Auth and server-controlled membership and permissions.
   Enable RLS on every exposed table and Storage bucket; deny access until a
   matching policy exists. Keep service-role credentials server-side. Prove with
   separate users that anonymous, unrelated-project and revoked members cannot
   read, mutate or download protected records; test every role and operation.
   Dashboard visibility must follow the same permissions enforced by the backend.
4. Preserve each screen and interaction; replace Claude persistence only after
   its semantics are known. Test camera/upload, task and schedule updates, finance,
   hours, exports, search, integrations, dark mode and mobile/PWA behavior.
5. Reconcile record counts, IDs, field values, foreign keys and file hashes.
   Repeat reconciliation after the final incremental copy before allowing writes.
6. Configure separate preview/production secrets, authorized auth redirect URLs,
   email delivery, region, least-privilege access and usage limits. Measure query
   plans, indexes, pagination, connection usage and asset sizes before tuning.
   Never CDN-cache authenticated responses or signed download URLs publicly.
7. Configure database and file backups with retention, recovery objectives and a
   tested restore into a separate environment. Database backups alone do not
   establish recovery of uploaded file contents.
8. Configure availability/error/auth alerts without logging secrets; exercise the
   alert delivery path. Record measured performance, expected usage and actual
   Vercel/Supabase plan costs before selecting paid capacity.
9. Validate Vercel preview routes, security headers, real browser flows and
   unauthorized access. Verify old URLs, photo shortcuts, PWA launches, robots
   behavior and third-party integrations before changing production entry points.
10. Record the last working deployment and database restore point. Rehearse
    rollback; stop writes before any database restore and reconcile newer records.
    Reverting a frontend deployment does not undo database changes safely.

The existing GitHub Pages site and Claude artifact remain the fallback. No
production entry point has been changed. A full migration and a production
readiness rating cannot be verified from the currently available source.

References:
- https://vercel.com/docs/project-configuration/vercel-json
- https://supabase.com/docs/guides/database/postgres/row-level-security
