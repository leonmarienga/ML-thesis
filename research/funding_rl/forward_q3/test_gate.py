"""Boundary checks for the metadata-only replay."""
import unittest
from replay import capture, normalize

class WindowGate(unittest.TestCase):
    def test_refusals(self):
        base=capture("openfema_full")["DisasterDeclarationsSummaries"][0]
        for bad in ({"fyDeclared":2025},{"declarationType":"EM"},{"declarationDate":"2026-10-01T00:00:00Z"},
                    {"declarationDate":"2026-06-30T23:59:59Z"},{"declarationDate":"2026-09-01T00:00:00+01:00"},
                    {"femaDeclarationString":"DR-0000-XX"},{"incidentEndDate":"2022-01-01T00:00:00Z"},
                    {"extra":None}):
            with self.subTest(change=bad), self.assertRaises(ValueError):
                normalize(base|bad)
