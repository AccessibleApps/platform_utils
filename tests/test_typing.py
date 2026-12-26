import unittest
from pathlib import Path

import platform_utils


class TestTyping(unittest.TestCase):

    def test_package_declares_inline_types(self) -> None:
        package_path = Path(platform_utils.__file__).parent

        self.assertTrue((package_path / "py.typed").is_file())
