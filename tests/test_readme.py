import unittest

class TestReadme(unittest.TestCase):
    def test_readme_linked_repositories(self):
        with open("README.md", "r") as readme_file:
            content = readme_file.read()
            self.assertIn("Dépôts liés", content)
            self.assertIn("[korpero-test/test](https://bitbucket.org/korpero-test/test)", content)
            self.assertIn("[a-mnassri/langgraph-topic-threads](https://github.com/a-mnassri/langgraph-topic-threads)", content)

if __name__ == '__main__':
    unittest.main()
