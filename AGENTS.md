# AGENTS.md — lie-detector-research

Исследовательский репозиторий: рынок, продукты, наука, право и техническая
реализуемость AI-решений в области детекции лжи для практикующего
полиграфолога в Украине.

Research repository: market, products, science, law and technical feasibility
of AI solutions in deception detection for a practicing polygraph examiner in
Ukraine.

## Rules

Repository rules are not restated here. This repository follows the ASRP
corporate standards, referenced through [`.asrp/project.yaml`](.asrp/project.yaml):

- Repository standard: `ASRP_Agents_Hierarchy/docs/standards/ASRP_REPOSITORY_STANDARD.md`
- Bilingual documentation: `ASRP_Agents_Hierarchy/docs/style/BILINGUAL_STANDARD.md`
- Agent integration: `ASRP_Agents_Hierarchy/docs/standards/ASRP_AGENT_INTEGRATION_STANDARD.md`

## Project-specific conventions

1. Every factual claim carries provenance: source URL and retrieval date.
2. Use `UNKNOWN` or `NOT VERIFIED` instead of guessing. Vendor claims are
   labelled as vendor claims, never as confirmed facts.
3. Every documentation page except the root README links back to the README
   in its own language at the top: [`README.md`](README.md) for English pages,
   [`README.ru.md`](README.ru.md) for Russian pages.
4. Working notes are in Russian. The root README, the changelog and the final
   report follow the bilingual standard as page pairs: `X.md` is English,
   `X.ru.md` is its complete Russian twin, and each starts with a
   language-switch line. A single file never mixes the two languages.
5. Ownership of directories, to avoid edit conflicts between agents:
   - `research/codex/` — Codex (products, market, business models).
   - `research_notes/` and `reports/` — Claude (science, AI/ML, law,
     technical build, final synthesis).
   - `README.md`, `AGENTS.md`, `CLAUDE.md`, `.asrp/` — Claude.
6. Commit only your own directories (`git add <dir>`, never `git add -A`),
   and run `git pull --rebase` before `git push`.
7. This is research, not legal advice. Legal conclusions must be confirmed by
   a qualified lawyer before acting on them.
8. This repository is intended to become public. Never commit personal data
   of the client (name, contacts, website, prices, analysis of the practice).
   Such material lives in `private/`, which is git-ignored. In committed
   files the client is "a practicing polygraph examiner in Ukraine".
9. Statements about competitors are facts with sources or explicitly
   labelled assessments, never unverified accusations.
