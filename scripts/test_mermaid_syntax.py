"""Regression cases for Markdown extraction and silent Mermaid label splits."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_mermaid_syntax as gate


class MermaidSyntaxTests(unittest.TestCase):
    def test_refuse_modified_browser_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / "mermaid.js"
            cache.write_bytes(b"unexpected content")
            with patch.object(gate, "BUNDLE", cache), self.assertRaisesRegex(ValueError, "SHA-256"):
                gate.bundle()

    def blocks(self, text, suffix=".md"):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ("example" + suffix)
            path.write_text(text, encoding="utf-8")
            return list(gate.diagrams(path))

    def test_source_lines_and_nested_examples(self):
        text = """~~~~markdown
```mermaid
ignored
```
~~~~

``` mermaid
sequenceDiagram
    A->>B: ok
```
~~~mermaid
flowchart LR
    A --> B
~~~
"""
        self.assertEqual(self.blocks(text), [
            (8, "sequenceDiagram\n    A->>B: ok"),
            (12, "flowchart LR\n    A --> B"),
        ])

    def test_standalone(self):
        for suffix in (".mmd", ".mermaid"):
            self.assertEqual(self.blocks("graph LR", suffix), [(1, "graph LR")])

    def test_unclosed_fence(self):
        with self.assertRaisesRegex(ValueError, "example.md:2: unclosed"):
            self.blocks("Title\n~~~mermaid\nsequenceDiagram\n")

    def test_silent_state_split(self):
        source = "stateDiagram-v2\n  declined --> active: prompt suppressed; condition still active"
        self.assertEqual(list(gate.unsafe_labels(source)), [1])
        self.assertEqual(list(gate.unsafe_labels(source.replace(";", "#59;"))), [])

    def test_sequence_messages_and_notes(self):
        source = """sequenceDiagram
    A->>B: dispatch; validate; record
    Note over A,B: first;<br/>second
    %% comment: ignored;
    B-->>A: ok#59; next
"""
        self.assertEqual(list(gate.unsafe_labels(source)), [1, 2])

    def test_flowchart_statement_separator(self):
        self.assertEqual(list(gate.unsafe_labels("graph LR\n A[Label: X] --> B;")), [])

    def test_only_diagram_labels(self):
        source = """---
title: first; second
---
stateDiagram-v2
    classDef idle fill:#fff,stroke:#555;
    state "bad; label" as B
"""
        self.assertEqual(list(gate.unsafe_labels(source)), [5])
        self.assertEqual(list(gate.unsafe_labels("sequenceDiagram\nalt A; B")), [1])
