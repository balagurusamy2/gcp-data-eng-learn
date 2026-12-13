"""The experiment's pipelines run for its own files only, and checks get no cloud access."""

from pathlib import Path

import pytest
import yaml

NAME = Path(__file__).resolve().parents[1].name
ROOT = Path(__file__).resolve().parents[3]


def workflow(kind):
    path = ROOT / ".github" / "workflows" / f"{NAME}-{kind}.yml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def triggers(kind):
    # YAML 1.1 reads the key `on` as the boolean True.
    return workflow(kind)[True]


@pytest.mark.parametrize("kind, event", [("ci", "pull_request"), ("cd", "push")])
def test_ac_1_1_and_1_3_runs_only_for_its_own_files(kind, event):
    assert triggers(kind)[event]["branches"] == ["main"]
    assert triggers(kind)[event]["paths"] == [
        f"experiments/{NAME}/**",
        f".github/workflows/{NAME}-{kind}.yml",
    ]


def test_ac_1_2_checks_get_no_cloud_access():
    ci = workflow("ci")
    assert list(triggers("ci")) == ["pull_request"]
    assert ci["permissions"] == {"contents": "read"}
    assert all("permissions" not in job for job in ci["jobs"].values())


def test_ac_4_3_release_never_runs_for_a_pull_request():
    assert set(triggers("cd")) == {"push", "workflow_dispatch"}
