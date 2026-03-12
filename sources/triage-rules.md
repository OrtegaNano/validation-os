# Triage Rules — Knowledge Update Agent (Validation OS)

These rules govern how incoming sources are evaluated before any knowledge file is modified.

---

## DOMAIN MAP

Each knowledge file covers a specific domain. Use this map to route sources to the correct file.

| Domain | Knowledge File | Key Topics |
|--------|---------------|------------|
| Positioning & differentiation | `01-positioning.md` | Competitive alternatives, unique attributes, value mapping, target customer, market category, positioning styles |
| Growth strategy & channels | `02-growth-strategy.md` | Four Fits alignment, channel-model matrix, channel prioritization, Bullseye process, growth motions |
| Funnel math & benchmarks | `03-funnel-math.md` | Conversion rates, CAC, LTV, paid ad benchmarks (Meta/Google/LinkedIn), unit economics, funnel templates |
| Customer psychology | `04-customer-intel.md` | JTBD, four forces of switching, Value Equation, Starving Crowd, market selection |
| Content strategy | `05-content-strategy.md` | Content-channel fit, Big 5 themes, ICE scoring, content cadence, platform-specific formats |
| Pricing | `06-pricing.md` | Pricing psychology, ticket-volume matrix, pricing by business model, pricing diagnostics |
| Outbound & email | `07-outbound-email.md` | Cold email mechanics, signal-based outbound, email sequences, value ladder, nurture templates |
| Tools & platforms | `08-tooling.md` | Landing page builders, cold email tools, ad platforms, LinkedIn automation, payment platforms, analytics, AI creative tools |
| Execution guides | `playbooks/*.md` | Step-by-step setup guides for specific channels and tools |

**Routing for `08-tooling.md`**: Any source that reviews, compares, or announces changes to marketing/sales tools routes here. This includes: tool comparison articles, pricing change announcements, new tool launches, platform UI changes, and feature updates.

**Routing for `playbooks/`**: Sources that describe step-by-step processes for setting up or using specific platforms. A Meta Ads Manager redesign article routes to `playbooks/meta-ads.md`. A new cold email deliverability guide routes to `playbooks/cold-email-setup.md`.

If a source spans multiple domains, evaluate it against each relevant file independently.

---

## THREE GATES OF EVALUATION

Every source must pass through three gates in sequence. A failure at any gate produces a verdict without evaluating subsequent gates.

### Gate 1: RELEVANCE

**Question**: Does this source contain information that maps to at least one domain in the map above?

**Pass criteria**:
- Contains data, frameworks, or insights related to at least one domain
- Is about marketing, growth, pricing, customer psychology, business strategy, OR marketing/sales tools

**Fail → verdict: SKIP**
- Source is about an unrelated domain (design, engineering, HR, etc.)
- Source is too generic to map to any specific knowledge file

### Gate 2: NOVELTY

**Question**: Does this source add something NOT already in the target file?

**Pass criteria** (any one is sufficient):
- Contains benchmarks more recent than those in the file (check dates in SOURCES tables)
- Introduces a framework or model not currently codified
- Fills a gap marked as `⚠️ Derived` or `⚠️ Estimated`
- Provides primary-source validation for data currently marked as synthesized
- Covers a sub-topic with no existing section
- **For `08-tooling.md`**: Introduces a new tool, reports a significant pricing change, or reports a tool being deprecated/acquired
- **For `playbooks/`**: Reports a significant UI or workflow change in a platform covered by an existing playbook

**Fail → verdict: SKIP**
- Data already present at equal or better recency
- Framework already codified (even if described differently)
- Tool already listed with same pricing and features

### Gate 3: QUALITY

**Question**: Is this source reliable enough to update the knowledge base?

**Pass criteria**:
- **For benchmark data**: Published methodology, named source, sample size disclosed or inferable, published within the last 18 months
- **For frameworks**: Published by a recognized practitioner, backed by evidence
- **For case studies**: Specific enough to extract generalizable patterns
- **For tool information**: From the tool's official website, a reputable review site (G2, Capterra), or a detailed hands-on comparison. NOT from the tool's own marketing material alone (cross-reference needed).
- **For playbook updates**: From official platform documentation or verified by hands-on testing

**Fail conditions**:
- No methodology disclosed for quantitative claims
- Data older than 18 months (for benchmarks)
- Single anecdote presented as a pattern
- Secondary aggregation with no original data
- **For tools**: Only source is the tool's own marketing copy (potential bias)

**If quality is borderline → verdict: REVIEW**

---

## VERDICTS

| Verdict | Meaning | Action |
|---------|---------|--------|
| `UPDATE` | Passes all three gates. Novel, relevant, quality information. | Ready for Phase 2: apply changes. |
| `REVIEW` | Relevant and novel but quality uncertain or requires judgment. | Move to `sources/review/`. Human decides. |
| `SKIP` | Fails relevance or novelty. Already covered or not applicable. | Register in `sources/archive/archive-log.md`, delete from inbox. |
| `CONFLICT` | Data directly contradicts existing validated data. | Move to `sources/review/`. Present both values. Human decides. |

---

## CONFLICT DETECTION

A conflict exists when:
- A new benchmark differs by more than 30% from existing for same metric/context
- A framework recommendation contradicts an existing decision rule
- A source challenges the validity of an existing framework
- **A tool's pricing or feature set has changed significantly from what's listed in `08-tooling.md`** (>20% price change or core feature added/removed)

When detected:
1. Do NOT overwrite
2. Present both values with full attribution
3. Note which has stronger evidence
4. Assign verdict `CONFLICT`

---

## TRIAGE REPORT FORMAT

Same format as Marketing OS. See SKILL.md for the Knowledge Updater agent.

```
# Triage Report — [date]

**Source**: [filename] | [type] | [author, year]

| # | Knowledge File | Verdict | Reason |
|---|---------------|---------|--------|
| 1 | `08-tooling.md` | UPDATE | New cold email tool with better pricing for validation use case |
| 2 | `03-funnel-math.md` | SKIP | Benchmarks 2023 < existing 2025 data |

---

### 1. `08-tooling.md` — UPDATE
- **Add** Section 2.4: [New tool] as budget alternative to Instantly ($X/month)
- **Update** Section 2.4: Instantly pricing from $37 to $39/month

---

Reply "approve all" or indicate specific numbers.
```

**Format rules**: Same as Marketing OS SKILL.md — summary table for all files, detail blocks only for UPDATE/REVIEW/CONFLICT, one-line changes, approval by number.

---

## ARCHIVE LOG

After triage:
- SKIP → register in `sources/archive/archive-log.md`, delete source from inbox
- REVIEW/CONFLICT → move to `sources/review/`
- UPDATE → remain in inbox until changes applied, then archive

Archive log format: `| # | Archivo | Tipo | Veredicto | Fecha procesado | Knowledge files afectados | Notas |`
