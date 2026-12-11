-- Draft D1 schema for the Lal Kitab / Jyotish rules table (version 0.1.0, 2026-12-11).
-- NOT APPLIED. Owner must approve before any database write.
-- Holds rule records only. No birth data, no chart results, no user data.
-- Rule text is not shown to users until source_cleared = 1 (owner clears each source;
-- see dossier/lalktb-third-party-register.md in ops-register).

CREATE TABLE IF NOT EXISTS rules (
  id             TEXT PRIMARY KEY,      -- e.g. BK28_0201, from the rule file
  source_file    TEXT NOT NULL,         -- rule file name, for audit
  system         TEXT,                  -- parashari, kp, lalkitab, ...
  engine_role    TEXT,                  -- foundation, event, timing, remedy, ...
  life_area      TEXT,
  input          TEXT,
  outcome        TEXT,
  timing         TEXT,
  strength_note  TEXT,
  remedy         TEXT,
  source         TEXT,                  -- source label as given; may be empty
  confidence     TEXT,
  extra_json     TEXT,                  -- classification and atom fields, kept as JSON
  source_cleared INTEGER NOT NULL DEFAULT 0,  -- 0 = hidden from users
  loaded_at      TEXT                   -- ISO date of load
);

CREATE INDEX IF NOT EXISTS idx_rules_system ON rules(system);
CREATE INDEX IF NOT EXISTS idx_rules_cleared ON rules(source_cleared);
