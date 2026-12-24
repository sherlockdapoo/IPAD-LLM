import unittest

import ipad_llm


class PackageMetadataTests(unittest.TestCase):
    def test_package_exposes_version(self) -> None:
        self.assertEqual(ipad_llm.__version__, "0.1.0")

    def test_version_is_non_empty(self) -> None:
        self.assertIsInstance(ipad_llm.__version__, str)
        self.assertTrue(ipad_llm.__version__.strip())


if __name__ == "__main__":
    unittest.main()
