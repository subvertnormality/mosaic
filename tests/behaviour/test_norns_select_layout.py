"""Characterise the stock norns SELECT menu outside the Mosaic manual."""

from pathlib import Path
import unittest


REPO = Path(__file__).resolve().parents[2]
# https://monome.org/docs/norns/reference/#folder-structure
HIDDEN_DIRECTORIES = {'.git', 'lib', 'data', 'crow', 'test', 'docs'}


class NornsSelectLayoutTests(unittest.TestCase):
    def test_install_exposes_only_the_mosaic_script(self):
        entries = list(REPO.glob('*.lua'))
        for directory in ('tests', 'tools', 'lib'):
            entries.extend((REPO / directory).rglob('*.lua'))
        paths = [entry.relative_to(REPO) for entry in entries]
        visible = sorted(path.as_posix() for path in paths
                         if HIDDEN_DIRECTORIES.isdisjoint(path.parts[:-1]))
        self.assertEqual(visible, ['mosaic.lua'])


if __name__ == '__main__':
    unittest.main()
