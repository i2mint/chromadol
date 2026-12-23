# About this build

This documentation was built on **2026-12-23 15:49 UTC** from commit b8c90f9 on branch master, for **chromadol 0.1.9** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | b8c90f9c445acdb5da30db34fecefdba8fe1b693 |
| Branch              | master                                   |
| Tags at this commit | 0.1.9                                    |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/chromadol      |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/chromadol                                                              |
| Run          | 51372966516                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 98dc3d1426c18d5fdb7c423085de801895ea3d9a (in the history of the built commit) |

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

Latest release: 0.1.9, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/chromadol && cd chromadol
git checkout b8c90f9c445acdb5da30db34fecefdba8fe1b693
pip install "epythet==0.2.28"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
