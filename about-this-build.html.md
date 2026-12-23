# About this build

This documentation was built on **2026-12-23 16:03 UTC** from commit 9b7290a on branch master, for **chromadol 0.1.10** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 9b7290af1953e0e47e61748c1fcc1123d96ceb53 |
| Branch              | master                                   |
| Tags at this commit | 0.1.10                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/chromadol      |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/chromadol                                                              |
| Run          | 51375753948                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 95e1c80ddea32306f8bc7653ed58e1ee970ed9b1 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.28  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #006c35                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.10, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/chromadol && cd chromadol
git checkout 9b7290af1953e0e47e61748c1fcc1123d96ceb53
pip install "epythet==0.2.28"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
