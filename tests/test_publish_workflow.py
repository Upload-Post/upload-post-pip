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
        self.head, self.build, self.tests, self.publish = re.split(
            r"^  (?:build|test|publish):\n", self.workflow, flags=re.M)

    def test_every_action_is_pinned_to_a_commit(self):
        uses = re.findall(r"uses: (.*)", self.workflow)
        self.assertTrue(uses)
        for action in uses:
            self.assertRegex(action, r"^\S+@[0-9a-f]{40}\s*$")

    def test_build_and_test_jobs_are_read_only(self):
        self.assertNotIn("permissions:", self.head)
        for job in (self.build, self.tests):
            self.assertRegex(job, r"permissions:\n {6}contents: read\n {4}\S")
            self.assertNotRegex(job, r"secrets\.|github\.token")

    def test_build_job_only_installs_pinned_tools(self):
        self.assertEqual(re.findall(r"pip install (.*)", self.build),
                         ["--require-hashes -r .github/build-requirements.txt"])
        self.assertIn("python -m build --no-isolation", self.build)
        self.assertIn("pytest", self.tests)
        self.assertIn("needs: [build, test]", self.publish)

    def test_publish_job_takes_the_packages_by_the_id_build_reported(self):
        self.assertIn("artifact_id: ${{ steps.upload.outputs.artifact-id }}", self.build)
        self.assertRegex(self.build, r"id: upload\n(?: {8}if: .*\n)? {8}uses: actions/upload-artifact@")
        download = re.split(r"^ {6}- ", self.publish.split("actions/download-artifact@")[1], flags=re.M)[0]
        self.assertIn("artifact-ids: ${{ needs.build.outputs.artifact_id }}", download)
        self.assertNotRegex(download, r"(?m)^ +(name|pattern):")

    def test_publish_job_runs_no_project_code(self):
        self.assertIn("id-token: write", self.publish)
        self.assertNotIn("actions/checkout", self.publish)
        self.assertNotIn("run:", self.publish)


if __name__ == "__main__":
    unittest.main()
