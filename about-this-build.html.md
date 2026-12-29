# About this build

This documentation was built on **2026-12-29 19:12 UTC** from commit a28ef1b on branch master, for **git2py 0.0.9** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | a28ef1b1c3c4f3cd466efaf0e36f63ed9965c277 |
| Branch              | master                                   |
| Tags at this commit | 0.0.9                                    |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/git2py         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/git2py                                                                 |
| Run          | 52593483689                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 544e168462d8e8332ed02a3891b81ad542697cff (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #93332f                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.9, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/git2py && cd git2py
git checkout a28ef1b1c3c4f3cd466efaf0e36f63ed9965c277
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
