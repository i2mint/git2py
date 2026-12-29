> built 2026-12-29 19:12 UTC from a28ef1b (master) · git2py 0.0.9. Details: build_info.json

# index.html.md

# git2py

Some git (gitlab and github) tools.

To install:	`pip install git2py`

Note: The intent of this package was to provide a simple, high-level interface to git.
Namely to github and gitlab, allowing for easy access to the resources of these
platforms, and that would be easy to extend to other platforms.

What ended up happening is that we accumulated some useful tools, but stopped
development after our main purpose was acheived (migrating from gitlab to github).

We may pick this project up again in the future, but for now, it’s in a state of
“good enough for now”, and we’re keeping it around to use the tools we’ve built.

You may want to check out some other projects that may have more active development:

- [hubcap](https://github.com/thorwhalen/hubcap): A mapping interface to github
- [ps](https://github.com/thorwhalen/ps): Call any available system command from python
- some bits of
  [wads](https://github.com/i2mint/wads/blob/b82a534bfc9c3f20713e0768291c67c9c2467e01/wads/util.py#L39) and
  [isee](https://github.com/i2mint/isee/blob/54fa4b2343cb2510f7a9cc34fe4e512ef6050795/isee/common.py#L17)


# api.html.md

# API reference

| [`git2py`](_autosummary/git2py.html.md#module-git2py)   | Git tools.   |
|-------------------------------------------------------------------------|--------------|


# _autosummary/git2py.html.md

# git2py

Git tools.

#### NOTE
The intent of this package was to provide a simple, high-level interface to git.
Namely to github and gitlab, allowing for easy access to the resources of these
platforms, and that would be easy to extend to other platforms.

What ended up happening is that we accumulated some useful tools, but stopped
development after our main purpose was acheived (migrating from gitlab to github).

We may pick this project up again in the future, but for now, it’s in a state of
“good enough for now”, and we’re keeping it around to use the tools we’ve built.

You may want to check out some other projects that may have more active development:

- [hubcap](https://github.com/thorwhalen/hubcap): A mapping interface to github
- [ps](https://github.com/thorwhalen/ps): Call any available system command from python
- some bits of
  [wads](https://github.com/i2mint/wads/blob/b82a534bfc9c3f20713e0768291c67c9c2467e01/wads/util.py#L39) and
  [isee](https://github.com/i2mint/isee/blob/54fa4b2343cb2510f7a9cc34fe4e512ef6050795/isee/common.py#L17)

### Modules

| [`gitlab_utils`](_autosummary/git2py.gitlab_utils.html.md#module-git2py.gitlab_utils)   | Stores to talk to gitlab, using requests.           |
|--------------------------------------------------------------------------------------------|-----------------------------------------------------|
| [`migration`](_autosummary/git2py.migration.html.md#module-git2py.migration)         | Migrate git repositories between GitHub and GitLab. |


# _autosummary/git2py.gitlab_utils.html.md

# git2py.gitlab_utils

Stores to talk to gitlab, using requests.

### Example

```text
ogl = GitLabAccessor(base_url="http://...", project_name=None)

print(ogl.get_project_names())  # prints all project names
ogl.set_project("PROJECT_NAME")  # sets the project to "PROJECT_NAME"
print(
    ogl.get_branch_names()
)  # gets the branch names of current project (as set previously)
print(
    ogl.get_branch("master")
)  # gets a json of information about the master branch of current project.
```

### Functions

| `get_request_constructor`()   |    |
|-------------------------------|----|
| `mk_url_factory`(base_url)    |    |

### Classes

| `GitLabAccessor`([base_url, project_name, ...])                                                 |    |
|-------------------------------------------------------------------------------------------------|----|
| [`GitlabProjectReader`](_autosummary/git2py.gitlab_utils.html.md#git2py.gitlab_utils.GitlabProjectReader)(base_url[, private_token]) |    |

### *class* git2py.gitlab_utils.GitlabProjectReader(base_url, private_token=None)

Bases: `KvReader`


# _autosummary/git2py.migration.html.md

# git2py.migration

Migrate git repositories between GitHub and GitLab.

### Functions

| `cd`(path)                                                                         |                                            |
|------------------------------------------------------------------------------------|--------------------------------------------|
| `create_issues_from_wikis`(gitlab_project)                                         |                                            |
| `git`(\*args)                                                                      |                                            |
| [`is_empty_github_repo`](_autosummary/git2py.migration.html.md#git2py.migration.is_empty_github_repo)(github_repo) | True if Github lists no branch and no tag. |
| `migrate_project`(gitlab_project, ...)                                             |                                            |
| `mirror_repo`(\*args, \*\*kwargs)                                                  |                                            |
| `npm`(\*args)                                                                      |                                            |
| `run_cmd_line`(exe, \*args)                                                        |                                            |
| `update_file`(path, pattern, replace)                                              |                                            |
| `work_under_tmp_dir`(func)                                                         |                                            |

### Classes

| `Migration`(gitlab_base_url, gitlab_token, ...)   |    |
|---------------------------------------------------|----|

### git2py.migration.is_empty_github_repo(github_repo)

True if Github lists no branch and no tag. An answer that is an error is raised.


# about-this-build.html.md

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


