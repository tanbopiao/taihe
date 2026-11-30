"""太和算子测试：登记、冲突现形、显式调和、溯源、保合无失。"""

import unittest

from taihe import TaiheError, TaiheMerge


def build(*pairs):
    m = TaiheMerge()
    for sid, mapping in pairs:
        m.add_source(sid, mapping)
    return m


class TestAddSource(unittest.TestCase):
    def test_add_ok(self):
        m = build(("a", {"k": 1}), ("b", {"j": 2}))
        self.assertEqual(m.provenance("k"), ["a"])
        self.assertEqual(m.provenance("j"), ["b"])

    def test_empty_id_rejected(self):
        with self.assertRaises(TaiheError):
            TaiheMerge().add_source("", {})

    def test_non_mapping_rejected(self):
        with self.assertRaises(TaiheError):
            TaiheMerge().add_source("a", [1, 2])

    def test_duplicate_source_rejected(self):
        m = build(("a", {"k": 1}))
        with self.assertRaises(TaiheError):
            m.add_source("a", {"k": 9})
        self.assertEqual(m.provenance("k"), ["a"])  # 只增不覆盖


class TestConflicts(unittest.TestCase):
    def test_no_conflict(self):
        m = build(("a", {"k": 1}), ("b", {"j": 2}))
        self.assertEqual(m.conflicts(), {})

    def test_conflict_detected(self):
        m = build(("a", {"k": 1}), ("b", {"k": 2}))
        self.assertEqual(m.conflicts(), {"k": {"a": 1, "b": 2}})

    def test_same_value_no_conflict(self):
        m = build(("a", {"k": 1}), ("b", {"k": 1}))
        self.assertEqual(m.conflicts(), {})


class TestMerge(unittest.TestCase):
    def test_merge_without_conflict(self):
        m = build(("a", {"k1": 1}), ("b", {"k2": 2}))
        self.assertEqual(m.merge(), {"k1": 1, "k2": 2})

    def test_conflict_without_resolver_rejected(self):
        m = build(("a", {"k": 1}), ("b", {"k": 2}))
        with self.assertRaises(TaiheError) as ctx:
            m.merge()
        self.assertIn("冲突现形", str(ctx.exception))

    def test_conflict_resolved_explicitly(self):
        m = build(("a", {"k": 1}), ("b", {"k": 2}))
        out = m.merge(lambda key, by_source: by_source["b"])
        self.assertEqual(out, {"k": 2})

    def test_merge_deterministic(self):
        def run():
            m = build(("z", {"x": 1, "c": 3}), ("a", {"x": 2, "d": 4}))
            return m.merge(lambda k, v: max(v.values(), key=repr))

        self.assertEqual(run(), run())


class TestProvenanceAndVerify(unittest.TestCase):
    def test_provenance_multi_source(self):
        m = build(("a", {"k": 1}), ("b", {"k": 1}), ("c", {"j": 2}))
        self.assertEqual(m.provenance("k"), ["a", "b"])
        self.assertEqual(m.provenance("j"), ["c"])
        self.assertEqual(m.provenance("ghost"), [])

    def test_verify_ok(self):
        m = build(("a", {"k1": 1}), ("b", {"k2": 2, "k1": 1}))
        ok, detail = m.verify(m.merge())
        self.assertTrue(ok)
        self.assertIn("保合无失", detail)

    def test_verify_detects_loss(self):
        m = build(("a", {"k1": 1}), ("b", {"k2": 2}))
        ok, detail = m.verify({"k1": 1})
        self.assertFalse(ok)
        self.assertIn("丢失", detail)

    def test_verify_detects_tamper(self):
        m = build(("a", {"k1": 1}))
        ok, detail = m.verify({"k1": 999})
        self.assertFalse(ok)
        self.assertIn("与源不一致", detail)


if __name__ == "__main__":
    unittest.main()
