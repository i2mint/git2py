"""A repository is mirrored only into a Github repository that is empty (no network needed)"""

from types import SimpleNamespace

import pytest
from github import (
    BadCredentialsException,
    GithubException,
    RateLimitExceededException,
    UnknownObjectException,
)

from git2py import migration
from git2py.migration import Migration

FAILURES = [
    RateLimitExceededException(403, {"message": "API rate limit exceeded"}, {}),
    BadCredentialsException(401, {"message": "Bad credentials"}, {}),
    GithubException(403, {"message": "Resource not accessible"}, {}),
    GithubException(500, {"message": "Server Error"}, {}),
    ConnectionError("no route"),
]
NOT_FOUND = UnknownObjectException(404, {"message": "Not Found"}, {})
NO_CONTENTS = GithubException(404, {"message": "This repository is empty."}, {})


def _give(answer):
    if isinstance(answer, Exception):
        raise answer
    return iter(answer)


def _github_repo(branches=(), tags=()):
    def get_contents(path):
        # what Github says of a repository whose default branch has no commit
        _give(branches), _give(tags)
        if "main" not in branches:
            raise NO_CONTENTS

    return SimpleNamespace(
        name="repo",
        get_branches=lambda: _give(branches),
        get_tags=lambda: _give(tags),
        get_contents=get_contents,
    )


class _Org:
    def __init__(self, found):
        self.found, self.created = found, []

    def get_repo(self, name):
        if isinstance(self.found, Exception):
            raise self.found
        return self.found

    def create_repo(self, name, **options):
        self.created.append(name)
        return _github_repo()


@pytest.fixture
def migrate(monkeypatch):
    """Migrate one repository into an organisation; gives what was mirrored and created"""

    def migrate(found, *, empty_repo=False):
        mirrored = []
        monkeypatch.setattr(
            migration, "mirror_repo", lambda *repos: mirrored.append(repos)
        )
        m = Migration.__new__(Migration)
        m._github_org = _Org(found)
        project = SimpleNamespace(description="", empty_repo=empty_repo)
        try:
            m._migrate_repo(project, "repo")
        finally:
            migrate.mirrored, migrate.created = len(mirrored), m._github_org.created
        return len(mirrored)

    return migrate


def test_an_empty_repository_is_mirrored_into(migrate):
    assert migrate(_github_repo()) == 1


def test_a_missing_repository_is_created_and_mirrored_into(migrate):
    assert migrate(NOT_FOUND) == 1 and migrate.created == ["repo"]


def test_nothing_to_mirror(migrate):
    assert migrate(_github_repo(), empty_repo=True) == 0


@pytest.mark.parametrize(
    "refs",
    [{"branches": ["main"]}, {"branches": ["work"]}, {"tags": ["v1"]}],
    ids=["default branch", "another branch", "a tag"],
)
def test_a_repository_with_content_is_left_as_it_is(migrate, refs):
    assert migrate(_github_repo(**refs)) == 0


@pytest.mark.parametrize("failure", FAILURES, ids=str)
@pytest.mark.parametrize("asked", ["branches", "tags"])
def test_a_failure_is_not_an_empty_repository(migrate, failure, asked):
    with pytest.raises(type(failure)):
        migrate(_github_repo(**{asked: failure}))
    assert migrate.mirrored == 0


@pytest.mark.parametrize("failure", FAILURES, ids=str)
def test_a_failure_is_not_a_missing_repository(migrate, failure):
    with pytest.raises(type(failure)):
        migrate(failure)
    assert migrate.mirrored == 0 and migrate.created == []
