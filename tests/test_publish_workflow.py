"""Publishing rights stay in a job that only handles the finished packages, and
every action and build tool is pinned.

Run with: python -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

PATH = Path(__file__).parent.parent / ".github/workflows/publish.yml"


@unittest.skipUnless(PATH.exists(), "the workflow is not in the source package")
class PublishWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.workflow = re.sub(r"(^|\s)#.*$", "", PATH.read_text(encoding="utf-8"), flags=re.M)
        self.head, self.build, self.publish = re.split(
            r"^  (?:build|publish):\n", self.workflow, flags=re.M)

    def test_every_action_is_pinned_to_a_commit(self):
        uses = re.findall(r"uses: (.*)", self.workflow)
        self.assertTrue(uses)
        for action in uses:
            self.assertRegex(action, r"^\S+@[0-9a-f]{40}\s*$")

    def test_build_job_is_read_only_and_pins_its_tools(self):
        self.assertNotIn("permissions:", self.head)
        self.assertRegex(self.build, r"permissions:\n {6}contents: read\n {4}\S")
        self.assertNotRegex(self.build, r"secrets\.|github\.token")
        # What builds the packages comes from the pinned file, and nothing else
        # is installed until they are uploaded.
        before_upload = self.build.split("actions/upload-artifact")[0]
        self.assertEqual(re.findall(r"pip install (.*)", before_upload),
                         ["--require-hashes -r .github/build-requirements.txt"])
        self.assertIn("python -m build --no-isolation", before_upload)

    def test_publish_job_runs_no_project_code(self):
        self.assertIn("id-token: write", self.publish)
        self.assertNotIn("actions/checkout", self.publish)
        self.assertNotIn("run:", self.publish)


if __name__ == "__main__":
    unittest.main()
