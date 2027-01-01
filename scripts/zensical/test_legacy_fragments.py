"""Compatibility markers belong to one reviewed heading."""

import unittest

from legacy_fragments import attach


class FragTests(unittest.TestCase):
    def test_alias_keeps_current_id_and_visible_title(self):
        self.assertEqual(
            attach('<h4 id="c5">Title</h4>', {"old": "c5"}),
            '<h4 id="c5"><span id="old" aria-hidden="true"></span>Title</h4>',
        )

    def test_missing_ambiguous_or_occupied_target(self):
        heading = '<h4 id="c5">Title</h4>'
        for html in ("", heading * 2, heading + '<a name="old"></a>', heading + '<p id="old">'):
            with self.subTest(html=html), self.assertRaises(ValueError):
                attach(html, {"old": "c5"})
