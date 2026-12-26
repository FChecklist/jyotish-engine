"""Muhurta data checks: all 27 nakshatras appear once, and the classes agree with the GR-D4 table already in the engine."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'core'))
from nakshatra import NAMES
from guidance_rules import NAK_CLASS
import muhurta as M

d = M.load()
listed = [n for c in d['classes'] for n in c['nakshatras']]
assert sorted(listed) == sorted(NAMES), 'every nakshatra exactly once'
for i in range(1, 28):
    assert M.for_nakshatra(i)['class'] == NAK_CLASS[i], f'class differs from GR-D4 for {NAMES[i - 1]}'
assert all(c['favourable_for'] for c in d['classes'])
assert d['taken_from'].startswith('https://x.com/') and d['author'] and d['verification'].startswith('unverified')
for bad in (0, 28):
    try: M.for_nakshatra(bad); raise AssertionError('accepted out of range')
    except ValueError: pass
print('test_muhurta ok: 27 nakshatras, 7 classes')
