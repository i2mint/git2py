"""A repository is mirrored only into a Github repository that is empty (no network needed)"""

import subprocess
import sys
from types import SimpleNamespace

import pytest
from github import (
    BadCredentialsException,
    GithubException,
    RateLimitExceededException,
    UnknownObjectException,
)

from git2py import migration
from git2py.migration import Migration, mirror_repo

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


def _github_repo(branches=(), tags=(), name="repo"):
    def get_contents(path):
        # what Github says of a repository whose default branch has no commit
        _give(branches), _give(tags)
        if "main" not in branches:
            raise NO_CONTENTS

    return SimpleNamespace(
        name=name,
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
        assert options["private"]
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
            assert all(source is project for source, _ in mirrored)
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


# -- the push itself, between local repositories


def _git(path, *args):
    identity = ["-c", "user.name=a", "-c", "user.email=a@example.invalid"]
    done = subprocess.run(
        ["git", "-C", str(path), *identity, *args], capture_output=True, text=True
    )
    assert done.returncode == 0, done.stderr
    return done.stdout


def _refs(path):
    listed = _git(path, "for-each-ref", "--format=%(refname) %(objectname)")
    return dict(line.split() for line in listed.splitlines())


@pytest.fixture
def source_and_target(tmp_path):
    source, target = tmp_path / "source", tmp_path / "target"
    subprocess.run(["git", "init", "-q", "-b", "main", str(source)], check=True)
    _git(source, "commit", "-q", "--allow-empty", "-m", "first")
    _git(source, "branch", "dev")
    _git(source, "tag", "v1")
    subprocess.run(["git", "init", "-q", "--bare", str(target)], check=True)
    return source, target


def _mirror(source, target):
    mirror_repo(
        SimpleNamespace(http_url_to_repo=str(source)),
        SimpleNamespace(clone_url=str(target)),
    )


def test_every_ref_is_mirrored(source_and_target, tmp_path, monkeypatch):
    source, target = source_and_target
    (tmp_path / "temp").mkdir()
    monkeypatch.setattr("tempfile.tempdir", str(tmp_path / "temp"))
    _mirror(source, target)
    assert list((tmp_path / "temp").iterdir()) == []
    assert _refs(target) == _refs(source) and len(_refs(target)) == 3


@pytest.mark.parametrize("ref", ["refs/heads/main", "refs/heads/work", "refs/notes/n"])
def test_what_the_target_has_by_then_is_kept(source_and_target, ref):
    source, target = source_and_target
    tree = _git(target, "hash-object", "-t", "tree", "-w", "/dev/null").strip()
    commit = _git(target, "commit-tree", tree, "-m", "theirs").strip()
    _git(target, "update-ref", ref, commit)
    if ref == "refs/heads/main":
        with pytest.raises(subprocess.CalledProcessError):
            _mirror(source, target)
        assert _refs(target) == {ref: commit}
    else:
        _mirror(source, target)
        assert _refs(target) == {**_refs(source), ref: commit}


@pytest.mark.skipif(sys.platform == "win32", reason="the refusal is a shell script")
def test_a_push_that_is_partly_refused_leaves_the_target_empty(
    source_and_target, tmp_path, monkeypatch
):
    """or the next run would take it for a repository that is done"""
    source, target = source_and_target
    hook = target / "hooks" / "update"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text('#!/bin/sh\ntest "$1" != refs/heads/main\n')
    hook.chmod(0o755)
    (tmp_path / "temp").mkdir()
    monkeypatch.setattr("tempfile.tempdir", str(tmp_path / "temp"))
    with pytest.raises(subprocess.CalledProcessError):
        _mirror(source, target)
    assert _refs(target) == {} and list((tmp_path / "temp").iterdir()) == []
