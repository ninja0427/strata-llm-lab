"""Check relationships in the selected historical review, not original payloads."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = {'native_vocabulary_decoded', 'detokenizer_output', 'parser_input',
          'parser_output', 'service_output', 'openai_content',
          'received_sse_content', 'assembled_content'}
SSE_STAGES = {'send_sha256', 'receive_sha256', 'saved_event_sha256', 'saved_file_sha256'}

def main():
    data = json.loads((ROOT / 'evidence/failure-localization.json').read_text(encoding='utf-8'))
    sources = json.loads((ROOT / 'evidence/sources.json').read_text(encoding='utf-8'))
    if not set(data['source_ids']).issubset({row['id'] for row in sources}):
        raise SystemExit('FAIL: source reference missing')
    rows = data['requests']
    if not rows or len({row['request_id'] for row in rows}) != len(rows):
        raise SystemExit('FAIL: empty or duplicate request selection')
    for row in rows:
        stages = row['content_sha256_by_stage']
        if set(stages) != STAGES:
            raise SystemExit('FAIL: unexpected observation boundaries')
        if set(row['sse_sha256']) != SSE_STAGES:
            raise SystemExit('FAIL: missing or unexpected transport boundaries')
        for group in (stages, row['sse_sha256']):
            if len(set(group.values())) != 1 or any(not re.fullmatch(r'[0-9a-f]{64}', value) for value in group.values()):
                raise SystemExit('FAIL: recorded hash relationship differs')
        if type(row['json_valid']) is not bool:
            raise SystemExit('FAIL: missing JSON validity observation')
        print(f"{row['request_id']}: json_valid={row['json_valid']}, finish={row['api_finish']}, DONE={row['sse_done_count']}")
    print('PASS: selected historical hash relationships are consistent; original payloads were not verified')

if __name__ == '__main__':
    main()
