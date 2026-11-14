import tomllib
import unittest
from pathlib import Path


class PyprojectTests(unittest.TestCase):
    def setUp(self) -> None:
        pyproject_path = Path(__file__).parent.parent / "pyproject.toml"

        with pyproject_path.open("rb") as pyproject_file:
            self.pyproject = tomllib.load(pyproject_file)

    def test_declares_cora_console_script(self) -> None:
        self.assertEqual(
            "cora.cora:main",
            self.pyproject["project"]["scripts"]["cora"],
        )

if __name__ == '__main__':
    unittest.main()
