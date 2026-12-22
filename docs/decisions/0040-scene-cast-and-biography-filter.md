# Scene cast and biography filtering

Status: accepted

Date: 22 December 2026

## Context

Scene cards listed only principal biography dependencies, while context inventory loaded every biography in the world. Cast expectation, biography need, viewpoint familiarity, and reader knowledge were not distinguished.

## Decision

An original-fiction authored scene declares `cast.appearing`, `cast.impacting`, and all five `dependencies` lists, even when a list is empty. Cast is an expectation, not an allowlist. Incidental people do not need biographies. Established recurring identities keep stable ids.

Cast entries may record viewpoint familiarity as `personal`, `sight`, `reputation`, or `stranger`, and may record `name_known` separately. Reader-facing identity secrets remain in `reader_withhold`.

Inventory loads biography sections for declared character dependencies, declared entity biographies, cast ids that resolve to biographies, and explicit `--include` requests. Other biographies appear only in a name-and-id catalog. Selection may request a catalog source. One expansion pass is allowed. Unresolved requests are not a final selection. Stored selections keep `inventory_includes` so brief assembly rebuilds the same inventory.

Invalid cast or dependency references fail validation. Semantic completeness remains a review matter and does not block prose.

World-article filtering is deferred.

This decision supersedes the earlier rule that original-fiction scenes without dependencies remain valid. Homeland extracted scenes stay on the previous optional contract.

## Consequences

- Live original-fiction scene cards declare cast and complete dependency lists.
- Context selections become stale when cast, dependencies, or inventory includes change.
- The novelist assignment and literary voice stay unchanged.
