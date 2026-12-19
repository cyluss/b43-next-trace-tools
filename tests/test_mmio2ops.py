"""Time stamps of QEMU vfio traces. The lines are synthetic."""
import pathlib
import tempfile
import unittest

from b43trace.bus import mmio2ops


def times(*stamps):
    """The op times of one configuration write for each time stamp."""
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "trace.txt"
        path.write_text("".join(
            f"{s}vfio_pci_write_config  (0000:00:00.0, @0x4, 0x6, len=0x2)\n" for s in stamps))
        return [op.ts for op in mmio2ops.parse_qemu_vfio(path)]


class QemuTime(unittest.TestCase):
    def test_time_without_a_fraction(self):
        with_zero, without = times("2026-12-19T03:16:02.000000Z ", "2026-12-19T03:16:02Z ")
        self.assertEqual(with_zero, without)

    def test_fraction_is_kept_and_time_is_utc(self):
        self.assertEqual(times("1970-01-01T00:00:01.250000Z "), [1.25])

    def test_seconds_form(self):
        self.assertEqual(times("7@12.5:"), [12.5])


if __name__ == "__main__":
    unittest.main()
