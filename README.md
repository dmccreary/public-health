# Introduction to Public Health

[![MkDocs](https://img.shields.io/badge/Made%20with-MkDocs-526CFE?logo=materialformkdocs)](https://www.mkdocs.org/)
[![Material for MkDocs](https://img.shields.io/badge/Material%20for%20MkDocs-526CFE?logo=materialformkdocs)](https://squidfunk.github.io/mkdocs-material/)
[![GitHub Pages](https://img.shields.io/badge/View%20on-GitHub%20Pages-blue?logo=github)](https://dmccreary.github.io/public-health/)
[![Claude Code](https://img.shields.io/badge/Built%20with-Claude%20Code-DA7857?logo=anthropic)](https://claude.ai/code)
[![Claude Skills](https://img.shields.io/badge/Uses-Claude%20Skills-DA7857?logo=anthropic)](https://github.com/dmccreary/ibook-skills)
[![p5.js](https://img.shields.io/badge/p5.js-ED225D?logo=p5.js&logoColor=white)](https://p5js.org/)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

## View the Live Site

Visit the interactive textbook at: [https://dmccreary.github.io/public-health/](https://dmccreary.github.io/public-health/)

## Overview

An interactive intelligent textbook covering core public health concepts, competencies, and frameworks as defined by CEPH, CDC, and WHO, spanning epidemiology, biostatistics, environmental health, health policy, and social determinants of health.

This is an interactive, AI-assisted intelligent textbook built with MkDocs and the Material theme. It is organized around a learning graph of **500 concepts** with explicit prerequisite dependencies, so that no chapter relies on a concept that has not yet been introduced. Content is organized into **20 chapters** and uses Bloom's Taxonomy (2001 revision) to target learning outcomes from remembering through creating.

The book includes **65 interactive MicroSims**, a glossary of 0 terms, 0 FAQ entries and 200 quiz questions. Whether you are a student, an educator, or a self-learner, everything runs directly in your browser.

## Site Status and Metrics

| Metric | Count |
|--------|-------|
| Concepts in Learning Graph | 500 |
| Chapters | 20 |
| MicroSims | 65 |
| Quiz Questions | 200 |
| Diagrams | 45 |
| Equations | 173 |
| Total Words | 164,406 |
| Links | 403 |
| Equivalent Pages | 701 |

**Development Stage:** Not specified

Metrics are generated from `docs/learning-graph/book-metrics.json`.

## Getting Started

### Clone the Repository

```bash
git clone https://github.com/dmccreary/public-health.git
cd public-health
```

### Install Dependencies

```bash
pip install mkdocs mkdocs-material
```

### Build and Serve Locally

This book builds with both MkDocs and [Zensical](https://zensical.org) (the
Rust-based successor to MkDocs from the Material for MkDocs team). Zensical
is the authoritative build for the deployed site; MkDocs remains as a
safety-net check (`mkdocs build --strict` still catches nav/link breaks
Zensical doesn't flag yet) during the transition.

```bash
# Zensical (the env the deployed site actually builds with)
conda activate zensical
zensical serve

# MkDocs (safety-net checks only)
conda activate mkdocs
mkdocs build --strict
```

Open your browser to `http://localhost:8000`.

### Deploy to GitHub Pages

Deployment is automatic: pushing to `main` triggers the
`.github/workflows/docs.yml` GitHub Actions workflow, which runs
`zensical build --clean` and publishes `site/` to GitHub Pages. There is no
manual deploy step — `mkdocs gh-deploy` is no longer used.

## Repository Structure

```
public-health/
├── docs/                          # MkDocs documentation source
│   ├── chapters/                  # Chapter content (index.md per chapter)
│   ├── sims/                      # Interactive MicroSims (main.html, script.js, index.md)
│   ├── learning-graph/            # Learning graph CSV/JSON and quality reports
│   │   ├── learning-graph.csv     # Concept dependencies
│   │   ├── learning-graph.json    # vis-network format
│   │   └── book-metrics.json      # Canonical book metrics
│   ├── glossary.md                # ISO 11179-style definitions
│   └── faq.md                     # Frequently asked questions
├── mkdocs.yml                     # MkDocs configuration
└── README.md                      # This file
```

## Reporting Issues

Found a bug, typo, or have a suggestion? Please report it at [GitHub Issues](https://github.com/dmccreary/public-health/issues).

Include a description of the problem, steps to reproduce, expected vs. actual behavior, and browser details for MicroSim problems.

## License

This work is licensed under the [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-nc-sa/4.0/).

- **Attribution** — Give appropriate credit with a link to the original
- **NonCommercial** — No commercial use without permission
- **ShareAlike** — Distribute contributions under the same license

## Acknowledgements

- **[MkDocs](https://www.mkdocs.org/)** and **[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)** - Static site generator and theme
- **[p5.js](https://p5js.org/)** - Creative coding library used for MicroSims
- **[vis-network](https://visjs.org/)** - Learning graph visualization
- **[Claude AI](https://claude.ai)** by Anthropic - AI-assisted content generation
- **[GitHub Pages](https://pages.github.com/)** - Free hosting

## Contact

**Dan McCreary**

- LinkedIn: [linkedin.com/in/danmccreary](https://www.linkedin.com/in/danmccreary/)
- GitHub: [@dmccreary](https://github.com/dmccreary)

Questions or suggestions? Connect on LinkedIn or open an issue on [GitHub](https://github.com/dmccreary/public-health/issues).
