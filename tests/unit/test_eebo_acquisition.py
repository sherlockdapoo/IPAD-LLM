import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ipad_llm.datasets import DatasetError
from ipad_llm.eebo_acquisition import (
    EeboRecord,
    _download_one,
    acquire_eebo_tcp,
    validate_tei_xml,
    load_free_catalog,
)


class EeboAcquisitionTests(unittest.TestCase):
    def test_catalog_accepts_dotted_tcp_identifiers_and_builds_xml_url(self):
        catalogue = (
            b'"TCP","Status"\\n'
            b'"K000039.000","Free"\\n'
        )
        with patch(
            "ipad_llm.eebo_acquisition._request_bytes", return_value=catalogue
        ):
            records, _ = load_free_catalog(expected_count=1)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].tcp_id, "K000039.000")
        self.assertEqual(
            records[0].xml_url,
            "https://raw.githubusercontent.com/"
            "textcreationpartnership/K000039.000/master/K000039.000.xml",
        )

    def test_catalog_accepts_non_dotted_tcp_identifiers(self):
        catalogue = b'"TCP","Status"\\n"A00002","Free"\\n'
        with patch(
            "ipad_llm.eebo_acquisition._request_bytes", return_value=catalogue
        ):
            records, _ = load_free_catalog(expected_count=1)
        self.assertEqual(records[0].tcp_id, "A00002")

    def test_catalog_rejects_malformed_tcp_identifiers(self):
        catalogue = b'"TCP","Status"\\n"K000039.invalid","Free"\\n'
        with patch(
            "ipad_llm.eebo_acquisition._request_bytes", return_value=catalogue
        ):
            with self.assertRaises(DatasetError):
                load_free_catalog(expected_count=1)

    def test_accepts_explicit_english_tei_language(self):
        xml = b'<TEI xmlns="http://www.tei-c.org/ns/1.0" xml:lang="eng"><text/></TEI>'
        self.assertEqual(validate_tei_xml(xml), ("valid_english", "eng"))

    def test_accepts_language_usage_identifier(self):
        xml = (
            b'<TEI xmlns="http://www.tei-c.org/ns/1.0">'
            b'<teiHeader><profileDesc><langUsage><language ident="eng"/>'
            b"</langUsage></profileDesc></teiHeader></TEI>"
        )
        self.assertEqual(validate_tei_xml(xml), ("valid_english", "eng"))

    def test_unknown_language_is_held_not_assumed_english(self):
        xml = b'<TEI xmlns="http://www.tei-c.org/ns/1.0"><text/></TEI>'
        self.assertEqual(validate_tei_xml(xml), ("language_unverified", None))

    def test_non_english_is_held(self):
        xml = b'<TEI xmlns="http://www.tei-c.org/ns/1.0" xml:lang="wel"><text/></TEI>'
        self.assertEqual(validate_tei_xml(xml), ("language_hold", "non_english"))

    def test_rejects_dtd_and_non_tei_documents(self):
        with self.assertRaises(DatasetError):
            validate_tei_xml(b'<!DOCTYPE TEI [<!ENTITY x "x">]><TEI/>')
        with self.assertRaises(DatasetError):
            validate_tei_xml(b"<html/>")

    def test_requires_explicit_download_confirmation(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(DatasetError):
                acquire_eebo_tcp(
                    Path(directory) / "private-data",
                    confirm_approved_source=False,
                )

    def test_existing_valid_xml_is_reused_without_network(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "xml" / "A000001.xml"
            target.parent.mkdir()
            content = b'<TEI xmlns="http://www.tei-c.org/ns/1.0" xml:lang="eng"/>'
            target.write_bytes(content)
            with patch("ipad_llm.eebo_acquisition.urllib.request.urlopen") as opened:
                result = _download_one(
                    EeboRecord("A000001", "https://example.invalid"),
                    root,
                    timeout=1,
                    retries=0,
                )
            opened.assert_not_called()
            self.assertEqual(result.status, "valid_english")
            self.assertEqual(result.sha256, hashlib.sha256(content).hexdigest())


if __name__ == "__main__":
    unittest.main()
