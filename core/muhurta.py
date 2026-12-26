"""Muhurta: which kind of work each day nakshatra is traditionally said to suit.
Project P11. Version 0.1.3. Change CHG-P11-20261226-MUH. Date 2026-12-26.
Why: the daily guidance (GR-D4) holds one short line per nakshatra class; this reads the fuller activity lists kept as data in
data/muhurta-nakshatra-classes.json (source and author are credited in that file; unverified tradition claim, not measured).
It only looks things up. It does not change the daily do and don't lines."""
import json, os
from nakshatra import NAMES                       # the engine's own spelling and order, 1..27
PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'muhurta-nakshatra-classes.json')

def load(path=PATH):
    with open(path, encoding='utf-8') as f: return json.load(f)

def for_nakshatra(n):
    """n = 1..27 -> the class record (class, nakshatras, favourable_for, avoid) that holds that nakshatra."""
    if not 1 <= n <= 27: raise ValueError('nakshatra number must be 1..27')
    return next(c for c in load()['classes'] if NAMES[n - 1] in c['nakshatras'])
