import pytest

def test_readme_linked_repositories():
    with open("README.md", "r") as readme_file:
        content = readme_file.read()
        assert "Dépôts liés" in content
        assert "[korpero-test/test](https://bitbucket.org/korpero-test/test)" in content
        assert "[a-mnassri/langgraph-topic-threads](https://github.com/a-mnassri/langgraph-topic-threads)" in content
