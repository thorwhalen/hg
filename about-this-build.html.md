# About this build

This documentation was built on **2026-12-23 19:29 UTC** from commit 40f6b60 on branch main, for **hg 0.0.10** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 40f6b60d3a571d2350c695907732c5abbca5ce0f |
| Branch              | main                                     |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/hg         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/hg                                                                 |
| Run          | 51418977990                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 40f6b60d3a571d2350c695907732c5abbca5ce0f (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                             |
|---------------|-----------------------------|
| theme         | auto (Sphinx theme shibuya) |
| accent        | #006e59                     |
| api_generator | autosummary                 |
| ignore        | tests/, scrap/, examples/   |
| agent_outputs | true                        |
| aggregates    | md                          |
| ai_artifacts  | true                        |

## Package on PyPI

Latest release: 0.0.10, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/hg && cd hg
git checkout 40f6b60d3a571d2350c695907732c5abbca5ce0f
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
