PRAGMA foreign_keys = ON;

CREATE TABLE entry_types (
  name TEXT PRIMARY KEY
);

CREATE TABLE citations (
  id INTEGER PRIMARY KEY,
  entry_type TEXT NOT NULL REFERENCES entry_types(name),
  author TEXT NOT NULL,
  title TEXT NOT NULL,
  journal TEXT,
  year INTEGER,
  volume TEXT,
  number TEXT,
  pages TEXT,
  month TEXT,
  booktitle TEXT,
  note TEXT,
  annote TEXT,
  howpublished TEXT,
  editor TEXT,
  series TEXT,
  address TEXT,
  organization TEXT,
  publisher TEXT,
  key TEXT,
  edition TEXT
);

CREATE TABLE tags (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE citation_tags (
  citation_id INTEGER NOT NULL REFERENCES citations(id) ON DELETE CASCADE,
  tag_id INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
  PRIMARY KEY (citation_id, tag_id)
);
