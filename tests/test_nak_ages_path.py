# Test for the nakshatra age file location (P11, change 12 Dec 2026, branch fix/p11-nak-path-2026-12-12).
# Why: the old code had a hard-coded path from another machine. These checks prove the environment variable works,
# the default is inside this repo, and a missing file gives an empty result instead of a crash.
import sys, os, json, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'core'))
import activation as A

# 1. No hard-coded machine path is left in the code.
src = open(os.path.join(os.path.dirname(__file__), '..', 'core', 'activation.py'), encoding='utf-8').read()
assert '/home/claude' not in src, 'hard-coded machine path is still in activation.py'

# 2. Default path points inside this repo.
assert A.DEFAULT_NAK_AGES.startswith(A._REPO_ROOT), A.DEFAULT_NAK_AGES

# 3. A file named by NAK_AGES_PATH is read.
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, 'nak.jsonl')
    with open(f, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps({'nakshatra': 'Swati', 'id': 'x', 'ages': [30, 60], 'kinds': ['golden'], 'text': 't', 'source': 's'}) + '\n')
    os.environ['NAK_AGES_PATH'] = f
    try:
        got = A.load_nak_ages()
    finally:
        del os.environ['NAK_AGES_PATH']
    assert got.get('Swati') and got['Swati'][0]['id'] == 'x', got

# 4. A missing file gives an empty result, not an error.
os.environ['NAK_AGES_PATH'] = os.path.join(tempfile.gettempdir(), 'no-such-file-p11.jsonl')
try:
    assert A.load_nak_ages() == {}
finally:
    del os.environ['NAK_AGES_PATH']
# 5. A folder given as the path is skipped, not an error.
with tempfile.TemporaryDirectory() as d:
    os.environ['NAK_AGES_PATH'] = d
    try:
        assert A.load_nak_ages() == {}
    finally:
        del os.environ['NAK_AGES_PATH']

# 6. A bad JSON line and a blank line are skipped; the good line still loads.
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, 'nak.jsonl')
    with open(f, 'w', encoding='utf-8') as fh:
        fh.write('not json\n\n' + json.dumps({'nakshatra': 'Swati', 'id': 'y', 'ages': [1], 'kinds': [], 'text': 't', 'source': 's'}) + '\n')
    os.environ['NAK_AGES_PATH'] = f
    try:
        got = A.load_nak_ages()
    finally:
        del os.environ['NAK_AGES_PATH']
    assert [r['id'] for r in got.get('Swati', [])] == ['y'], got
print('test_nak_ages_path ok')
