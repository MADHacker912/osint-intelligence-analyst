# Investigation Methodology & Analytical Rigor

## 1. Structured Investigation Methodology (The 7-Phase Standard)

OSINT investigations must adhere to a repeatable, audit-ready scientific framework:

### Phase 1: Define the Question (PIRs & Scope)
- Identify **Priority Intelligence Requirements (PIRs)**: What specific, bounded question must be answered?
  - *Bad Question*: "Find everything about example.com."
  - *Good Question*: "Identify the registrant entity, mail infrastructure providers, and associated subdomains for example.com to evaluate potential brand spoofing."
- Scope limits: Set clear timeframes, target entity boundaries, and depth constraints.

### Phase 2: Source Discovery & Evaluation
- Catalog available repositories, archives, and search indexes relevant to the target category.
- Apply the **NATO/Admiralty 6x6 Evaluation Code** to every prospective source:
  - Is the source primary (firsthand registrar record, authenticated certificate) or secondary (blog post, forum aggregation)?
  - Is there motive for bias, deception, or honeypot behavior?

### Phase 3: Passive Collection & Preservation
- Collect raw data systematically without modifying target states.
- Log exact retrieval timestamps (UTC), original URLs, IP addresses, and HTTP status codes.
- Compute SHA-256 hashes immediately upon artifact capture.

### Phase 4: Independent Verification & Triangulation
- Never rely on a single data point.
- **Triangulation Rule**: Validate each critical assertion using at least two independent, non-correlated sources (e.g., verifying server location via BGP routing data AND TLS certificate latency, not two DNS lookups pointing to the same Cloudflare proxy).

### Phase 5: Entity Correlation & Link Analysis
- Map relationships: Shared SSL certificates, common WHOIS registrant emails, shared Google Analytics IDs (`UA-*` / `G-*`), identical MX records, or unique SSH host keys.
- **Anti-False Positive Check**: Shared infrastructure (Cloudflare, AWS CloudFront, GoDaddy shared hosting) does NOT imply shared ownership. Discard false correlations caused by CDNs or multi-tenant IP space.

### Phase 6: Analytical Assessment & Hypothesis Testing
- Implement **Analysis of Competing Hypotheses (ACH)**:
  - Formulate multiple plausible hypotheses (e.g., H1: Legitimate brand migration, H2: Malicious phishing clone, H3: Abandoned legacy domain).
  - List evidence against each hypothesis rather than only looking for evidence that confirms one’s initial bias (Confirmation Bias mitigation).

### Phase 7: Structured Reporting
- Synthesize findings into clear executive summaries, detailed technical proofs, estimative language, and actionable recommendations.

---

## 2. Estimative Language & Confidence Standards (ICD 203)

In professional intelligence, analysts never use vague words like "maybe" or "definitely". Follow the Intelligence Community Directive (ICD) 203 analytic standard:

### Confidence Tiers:
- **High Confidence**:
  - Based on high-quality, corroborating information from multiple reliable sources.
  - Little to no contradictory evidence.
  - Logical chain of reasoning is robust.
- **Moderate Confidence**:
  - Information is credibly sourced and plausible, but lacks full corroboration.
  - Some uncertainties, gaps, or alternative explanations remain possible.
- **Low Confidence**:
  - Information is fragmented, unverified, or single-sourced from an untested provider.
  - Significant information gaps exist; represents an analytic inference rather than solid fact.

### Probability Expressions:
- **Almost Certain / Highly Likely**: 85% – 95%+ probability.
- **Likely / Probable**: 60% – 80% probability.
- **Roughly Even Chance**: 40% – 60% probability.
- **Unlikely / Improbable**: 20% – 40% probability.
- **Highly Unlikely**: 5% – 20% probability.

---

## 3. Cognitive Biases in Investigations & How to Defend

1. **Confirmation Bias**: Searching only for clues that prove your initial hunch.
   - *Defense*: Actively assign 10 minutes to formulate evidence *disproving* your favorite hypothesis.
2. **Mirror Imaging**: Assuming target actors think, prioritize, and operate like you.
   - *Defense*: Study adversary TTPs (Tactics, Techniques, and Procedures) and cultural/operational context.
3. **Availability Heuristic**: Overweighting recent or easily retrieved search results.
   - *Defense*: Force deep-page indexing, archive searching, and raw source validation.
