# Workflow: Username Research & Identity Correlation

A rigorous, privacy-compliant standard operating procedure for auditing public handles and digital footprints.

---

## Phase 1: Handle Evaluation & Entropy Assessment
1. **Calculate Name Entropy**:
   - Low Entropy: Common names or words (`alex`, `jordan_smith`, `dark_knight`). High probability of false positives.
   - High Entropy: Alphanumeric or unique pseudonyms (`k4z3_b0t_99`, `v3ctor_x86`). Reliable candidate for cross-platform link analysis.
2. **Variant Formulation**:
   - Identify predictable permutations: `user`, `user_`, `user123`, `real_user`, `user-dev`.

---

## Phase 2: Passive Platform Enumeration
1. **Run Automated Multi-Engine Scanning**:
   - Execute Sherlock or Maigret in passive mode:
     ```bash
     sherlock target_handle --timeout 10 --csv
     ```
2. **Target Technical & Developer Repositories First**:
   - GitHub: `https://github.com/target_handle`
   - GitLab: `https://gitlab.com/target_handle`
   - Keybase: `https://keybase.io/target_handle` (High-confidence cryptographic proofs linking multiple social identities).
   - HackerNews: `https://news.ycombinator.com/user?id=target_handle`

---

## Phase 3: Profile Verification & Corroboration
For every detected account profile, verify against the **Triangulation Matrix**:
- [ ] **Avatar Consistency**: Does the profile picture match or share reverse-search lineage (via Google Lens / Yandex)?
- [ ] **Bio Text & Syntax**: Are unique bio phrases, pronouns, or project links identical?
- [ ] **Creation Timelines**: Do account creation dates follow a plausible chronological progression?
- [ ] **Cross-Linking**: Does Profile A link to Profile B, which links back to Profile A?
- [ ] **Writing Style**: Are specific technical terms, regional spelling patterns, or languages shared?

---

## Phase 4: False-Positive Elimination
- Discard matches where:
  - Account was created after the investigation began (potential impersonation).
  - Activity is located in a geographic/linguistic region completely inconsistent with target profile.
  - Profile belongs to a totally different topical domain without cross-referencing proof.

---

## Phase 5: Defensive Remediation / Reporting
- For self-audits: Provide instructions for deleting stale accounts, removing exposed commit emails on GitHub, and enabling MFA.
