from __future__ import annotations

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _pyproject() -> dict[str, object]:
    with (ROOT / "pyproject.toml").open("rb") as stream:
        return tomllib.load(stream)


def test_package_metadata_uses_the_markdown_readme_and_mit_license_file() -> None:
    project = _pyproject()["project"]

    assert project["readme"] == {
        "file": "README.md",
        "content-type": "text/markdown",
    }
    assert project["license"] == "MIT"
    assert project["license-files"] == ["LICENSE"]


def test_package_metadata_exposes_only_the_four_canonical_project_urls() -> None:
    project = _pyproject()["project"]

    assert project["urls"] == {
        "Homepage": ("https://github.com/qingyou0420/trueheart-openai-agents-example"),
        "Source": "https://github.com/qingyou0420/trueheart-openai-agents-example",
        "Issues": (
            "https://github.com/qingyou0420/trueheart-openai-agents-example/issues"
        ),
        "Security": (
            "https://github.com/qingyou0420/trueheart-openai-agents-example/"
            "security/policy"
        ),
    }


def test_development_extra_contains_the_exact_reviewed_tool_set() -> None:
    project = _pyproject()["project"]

    assert sorted(project["optional-dependencies"]["dev"]) == sorted(
        [
            "build>=1.2,<2",
            "mypy>=1.15,<2",
            "pytest>=8,<9",
            "ruff>=0.11,<1",
        ]
    )


def test_package_contract_preserves_runtime_backend_and_strict_tooling() -> None:
    pyproject = _pyproject()
    project = pyproject["project"]

    assert pyproject["build-system"] == {
        "requires": ["setuptools==84.0.0"],
        "build-backend": "setuptools.build_meta",
    }
    assert project["requires-python"] == ">=3.11"
    assert project["dependencies"] == [
        "openai-agents>=0.20,<0.21",
        "trueheart-core==0.1.0",
    ]
    assert pyproject["tool"]["setuptools"]["packages"]["find"] == {"where": ["src"]}
    assert pyproject["tool"]["mypy"] == {
        "strict": True,
        "follow_untyped_imports": True,
    }
