import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('summary', Path(__file__).resolve().parents[1] / 'tools/summarize.py')
summary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(summary)

class EvidenceTests(unittest.TestCase):
    def test_aborted_trial_is_not_completed(self):
        low = summary.load('headroom12.json')
        self.assertFalse(low['primary_api_completion'])
        self.assertEqual(low['decision'], 'NOT_ADOPTED')

    def test_pdf_negative_result_is_preserved(self):
        data = summary.load('pdf.json')
        self.assertFalse(data['decision']['specialist_narration_append_adopted'])
        self.assertFalse(data['decision']['target_300s_met'])

    def test_table_is_reproducible_from_operands(self):
        self.assertEqual((summary.ROOT / 'research/measurement-tables.md').read_text(encoding='utf-8'), summary.render())

    def test_pair_record_shapes_and_cache_order(self):
        pairs = summary.load('json-cold-warm.json')['pairs']
        for p in pairs:
            self.assertEqual(len(p['json_valid']), len(p['native_token_counts']))
            self.assertEqual(len(p['actual_cache']), len(p['json_valid']))
            self.assertEqual(p['actual_cache'][0]['cached_tokens'], 0)
            self.assertGreater(p['actual_cache'][1]['cached_tokens'], 0)

if __name__ == '__main__':
    unittest.main()
