#!/usr/bin/env python3
"""Check ending graph routing data and rereading the logbook."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent

class EndingsTest(unittest.TestCase):
    def test_all_routes_and_contact_only_changes_epilogue(self):
        graph = json.loads((ROOT / 'data/dialogue/endings.json').read_text())
        for belief in ('believer', 'skeptic'):
            for trust in ('trust', 'doubt'):
                quiet = graph[f'ending_{belief}_{trust}_quiet']
                tom = graph[f'ending_{belief}_{trust}_tom']
                self.assertEqual(quiet['text'], tom['text'])
                self.assertEqual(quiet['next'], 'epilogue_quiet')
                self.assertEqual(tom['next'], 'epilogue_tom')
                self.assertIsNone(graph[quiet['next']]['next'])
                self.assertIsNone(graph[tom['next']]['next'])

    def test_rereading_replaces_belief(self):
        graph = json.loads((ROOT / 'data/dialogue/keeper_intro.json').read_text())
        choices = graph['logbook_choice1']['choices']
        for previous in choices:
            for current in choices:
                flags = dict(previous['set_flag'])
                flags.update(current['set_flag'])
                self.assertNotEqual(flags['believer'], flags['skeptic'])
                self.assertEqual(flags, current['set_flag'])

if __name__ == '__main__':
    unittest.main()
