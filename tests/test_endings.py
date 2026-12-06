#!/usr/bin/env python3
"""Check terminal outcome graph data and rereading the logbook."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent

class EndingsTest(unittest.TestCase):
    def test_four_terminal_outcomes_and_epilogue_variants(self):
        graph = json.loads((ROOT / 'data/dialogue/endings.json').read_text())
        expected = {f'ending_{belief}_{trust}' for belief in ('believer', 'skeptic') for trust in ('trust', 'doubt')}
        self.assertEqual(set(graph), expected)
        for node in graph.values():
            self.assertIsNone(node['next'])
            self.assertTrue(node['text'])
            self.assertEqual(set(node['epilogue']), {'tom', 'quiet'})
            self.assertTrue(node['epilogue']['tom'])
            self.assertTrue(node['epilogue']['quiet'])
            self.assertNotEqual(node['epilogue']['tom'], node['epilogue']['quiet'])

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
