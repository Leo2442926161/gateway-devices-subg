"""Validate the single-file contract and state-only display."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import samples


class Validation(unittest.TestCase):
    """Exercise valid metadata and malformed declarations."""

    def test_adapter(self) -> None:
        """Keep permissions independent of report decoding."""
        source = samples.ROOT / "devices/example/temperature.cpp"
        name, cases, field = samples._validate(source)
        self.assertEqual(name, "example.temperature")
        self.assertEqual(field["reportDivisor"], 100)
        self.assertTrue(field["hasState"])
        self.assertFalse(field["canGet"] or field["canSet"] or field["canInvoke"])
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "demo/air.cpp"
            path.parent.mkdir()
            data = source.read_text()
            for bad in [data.splitlines()[0], data.replace("centi_celsius", "centi_percent"),
                        data + '// @case "aa" 40000', data + '// @case "aa" true',
                        data + '// @case "a" null', data + '// @case "" null', data + '// @set temperature']:
                path.write_text(bad + "\n")
                with self.assertRaises(ValueError):
                    samples._validate(path)


if __name__ == "__main__":
    unittest.main()
