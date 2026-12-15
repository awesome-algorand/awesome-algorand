# Contributing to Awesome Algorand

Quick guide for contributing to this curated list of Algorand resources.

Please note that this project follows the [Contributor Code of Conduct](code_of_conduct.md).

## What to Include

- **Yes:** Production-grade Algorand tools, Post-Quantum security libraries, AlgoKit/Puya tooling, AI & agentic infrastructure (MCP, x402, AC2), SDKs, wallets, infrastructure, and high-signal learning resources.
- **No:** Broken links, archived or unmaintained repos, duplicates, generic multi-chain directories, marketing fluff, or deprecated legacy stacks (PyTeal, Beaker, Reach, AlgoSigner).

## Quality Bar

**All new listings must meet:**

- **5+ GitHub stars** for open-source repositories — this applies to every GitHub repo linked in a new entry, including one in the description, not only the primary URL (exceptions for official `algorand` / `algorandfoundation` / `algorand-devrel` resources).
- **Active maintenance** (recent commits, releases, or live production operation).
- **Clear documentation** and working links.
- **Direct Algorand relevance** (not generic multi-chain link farms).

**Formatting:**

- Use `- [Name](URL) - Brief factual description.`
- Keep descriptions to one concise sentence, starting with a capital letter and ending with a period.
- Describe what it does, not marketing claims.
- Keep entries sorted alphabetically by name within each section.
- One resource per PR (or a cohesive group sharing the same theme).

**Example:**

```markdown
- [puya](https://github.com/algorandfoundation/puya) - Official Python to TEAL compiler targeting the Algorand Virtual Machine (AVM).
```

## Local Validation

CI runs `awesome-lint`, `remark`, `typos`, `check-list-order.py`, `check-min-stars.py`, and `lychee`. Run everything locally with a single command:

```bash
./scripts/check.sh                # Run all checks
./scripts/check.sh --fix          # Auto-sort section lists and run all checks
./scripts/check.sh --install-hooks # Install pre-commit hooks via uv
```

Questions or suggestions? [Open an issue](https://github.com/awesome-algorand/awesome-algorand/issues).
