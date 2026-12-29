# git2py.migration

Migrate git repositories between GitHub and GitLab.

### Functions

| `cd`(path)                                                                         |                                            |
|------------------------------------------------------------------------------------|--------------------------------------------|
| `create_issues_from_wikis`(gitlab_project)                                         |                                            |
| `git`(\*args)                                                                      |                                            |
| [`is_empty_github_repo`](#git2py.migration.is_empty_github_repo)(github_repo) | True if Github lists no branch and no tag. |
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
