# RDAP lookup and rate-limit handling

The ipwhois library looks up registration information for an IP address,
using RDAP where available and falling back to legacy WHOIS in some paths.
The result describes the network allocation: the organization it is
registered to, the address range, country, and contact roles published by
the registry. This page describes using such lookups responsibly and
interpreting them within their limits. It complements the offline pattern in
this repository, which normalizes a bundled lookup fixture into a compact
record using the Python standard library. Package version, registry
connectivity, and live response behavior are not validated by this
repository, so pin a release and test against the registries you will query.

## What a lookup does and does not establish

A registration record identifies the holder of an address block, which is
often an internet provider, a cloud platform, a university, or a large
enterprise. It does not identify the person or device using an address at a
given moment. Addresses are reassigned, shared behind network address
translation, routed through VPN and proxy services, and allocated to cloud
tenants who change hourly. Country fields describe registration, not
necessarily physical location, and can be plainly wrong for anycast or
globally routed services. Use lookup results as network context for triage,
allowlisting decisions, and abuse reporting, not as attribution of an
individual.

Structure also varies. The five regional registries publish RDAP with a
common core but different extensions and contact practices, and some data is
redacted for privacy under regional policy. Code that assumes every field is
present will break on the first redacted or minimal record. Normalize into
your own record shape, as the offline pattern does, keeping the fields you
use, tolerating missing values, and retaining the raw response or a reference
to it when a result may need to be re-examined.

## Query discipline and rate limits

Registry services are shared infrastructure with rate limits and terms of
use. A consumer that looks up every address in a large log, one query each,
will be throttled and may be blocked. Design for restraint:

- **Cache aggressively.** Registration data changes slowly. Cache results by
  network or address with a time-to-live measured in days for most purposes,
  and cache negative or failed results briefly so a bad address is not
  re-queried in a loop.
- **Deduplicate before querying.** Reduce a log to distinct addresses, and
  where the question is about networks, distinct prefixes, before any lookup
  runs. This routinely cuts query volume by orders of magnitude.
- **Back off on throttling.** Treat rate-limit responses and timeouts as a
  signal to slow down with exponential backoff and jitter, not to retry
  immediately or in parallel. Parallelism against a registry endpoint should
  be low and deliberate.
- **Set timeouts.** A lookup without a timeout can stall a pipeline on a
  slow registry. Bound each query, and decide whether a missing enrichment
  blocks the record or is stored as unknown. For most enrichment uses,
  unknown is the right answer; the underlying event still matters.
- **Respect the terms.** Bulk harvesting of registry data, and using contact
  details for unsolicited outreach, are prohibited by registry terms in
  various forms. Keep queries tied to an operational purpose, and use bulk
  data products the registries publish if you genuinely need bulk coverage.

Private, reserved, and documentation address ranges have no meaningful
registration. Detect them locally and skip the network query entirely; the
answer is known in advance and querying wastes rate-limit budget. The same
applies to your own known ranges, which should be labelled from local
configuration rather than rediscovered through a registry.

## Interpreting fields with care

Network range and CIDR fields tell you the allocation size; a lookup for one
address inside a large provider block describes the provider, not the
customer. Autonomous system information, where obtained from a related
lookup, identifies the routing network, which is often more useful for
grouping addresses than the registration name. Organization names are free
text with inconsistent capitalization and abbreviations, so group on stable
identifiers where possible and treat name matching as fuzzy. Contact fields
are for network operations and abuse handling; an abuse contact receiving a
report should get evidence with timestamps and time zones, not a bare
address.

Timestamps in records, such as last-changed dates, describe registry updates,
not address activity. A recently changed record does not mean a recently
active host.

## Validation and operations

Test normalization against recorded fixtures covering each registry's shape,
redacted contacts, missing fields, and error responses, so registry quirks
are caught without live queries. In production, log query counts, cache hit
rate, throttling responses, and lookup latency; a sudden rise in queries
usually means an upstream change duplicated work. Pin the library version and
record it with results, because parsing behavior changes between releases.
Store the lookup time with every enriched record, since registration data is
a snapshot and an address can move to a different holder later; an old
enrichment presented as current fact misleads investigations. Finally, keep
the enrichment optional and degradable: if registries are unreachable, the
system should keep processing events with unknown network context and say so,
rather than failing closed on a third-party information service.
