"""Recompute tables from archived public evidence. No network or inference."""
import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    return json.loads((ROOT / 'evidence' / name).read_text(encoding='utf-8'))['data']

def render():
    lines = ['# Measurement tables', '', 'Generated from published historical JSON. These are saved observations, not new model runs.', '', '## Headroom', '', '| Trial | Prompt tokens | Output tokens | Decode seconds | Recomputed tokens/s | Minimum available GiB | Completed |', '|---|---:|---:|---:|---:|---:|---|']
    low = load('headroom12.json')
    lines.append(f"| headroom12 (aborted) | {low['primary_server_interrupted_timings']['prompt_n']} | {low['primary_server_interrupted_timings']['predicted_n']} | {low['primary_server_interrupted_timings']['predicted_ms']/1000:.4f} | — | {low['runtime_min_recorded_gib']:.3f} | {low['primary_api_completion']} |")
    for case in load('headroom19.json')['cases']:
        a = case['assessment']
        rate = a['engine_generated'] / a['decode_s']
        if not math.isclose(rate, a['decode_tok_s'], rel_tol=1e-9):
            raise ValueError('Headroom rate does not match its source operands')
        lines.append(f"| headroom19 / {case['stage']} | {a['actual_prompt_tokens']} | {a['engine_generated']} | {a['decode_s']:.4f} | {rate:.3f} | {case['run_min_available_GiB']:.3f} | {case['api_complete']} |")
    lines += ['', 'Source: [headroom12](../evidence/headroom12.json), [headroom19](../evidence/headroom19.json). Interrupted speed is not ranked against completed tasks. Each headroom19 row is one run.', '', '## PDF workflow', '', '| Archived case ID | Requests | Workflow seconds | Prefill seconds | Generation seconds | Output tokens |', '|---|---:|---:|---:|---:|---:|']
    for case in load('pdf.json')['cases']:
        s = case['summary']
        lines.append(f"| {case['id']} | {s['requests']} | {s['runtime_s']:.3f} | {s['prefill_s']:.3f} | {s['generation_s']:.3f} | {s['output_tokens']} |")
    lines += ['', 'Source: [PDF record](../evidence/pdf.json). `old657` had competing work. Cross-clock residuals are not network latency. The final narration change was not adopted.', '', '## Structured output', '', '| Pair | Condition | Identical content | JSON-valid responses | Native tokens, cold / warm |', '|---|---|---|---|---|']
    counts = {}
    for pair in load('json-cold-warm.json')['pairs']:
        counts.setdefault(pair['condition'], [0, 0])
        counts[pair['condition']][0] += int(pair['content_equal'])
        counts[pair['condition']][1] += 1
        lines.append(f"| {pair['arm']} | {pair['condition']} | {pair['content_equal']} | {sum(pair['json_valid'])}/{len(pair['json_valid'])} | {' / '.join(map(str, pair['native_token_counts']))} |")
    lines += ['', 'Identical-content pairs: ' + '; '.join(f'{k}: {v[0]}/{v[1]}' for k, v in sorted(counts.items())) + '.', '', 'Source: [cold/warm pair record](../evidence/json-cold-warm.json). B used the recorded default presence penalty; P set it to zero. These are small descriptive samples, not an estimated population rate.', '', '## Reading workflow', '', '| Request | Role | Prompt / cached | Completion tokens | HTTP seconds | Finish | DONE observed |', '|---|---|---|---:|---:|---|---|']
    for r in load('reading-workflow.json')['requests']:
        lines.append(f"| {r['request']} | {r['role']} | {r['prompt_tokens']} / {r['cached_tokens']} | {r['completion_tokens']} | {r['http_wall_s']:.3f} | {r['finish_reason']} | {r['DONE']} |")
    lines += ['', 'Source: [reading workflow](../evidence/reading-workflow.json). Request completion and semantic acceptance are separate.', '']
    return '\n'.join(lines)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--check', action='store_true')
    group.add_argument('--write', action='store_true')
    args = parser.parse_args()
    text = render()
    target = ROOT / 'research/measurement-tables.md'
    if args.check:
        if not target.is_file() or target.read_text(encoding='utf-8') != text:
            raise SystemExit('FAIL: generated measurement tables differ')
        print('PASS: tables match archived evidence and rate arithmetic')
    elif args.write:
        target.write_text(text, encoding='utf-8')
        print('Wrote research/measurement-tables.md')
    else:
        print(text)

if __name__ == '__main__':
    main()
