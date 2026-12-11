import io, json, os, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lookup"))
import index, search  # noqa: E402
from test_lookup import CATALOG, only_catalog  # noqa: E402


class Embedder:
    """Stands in for the model: remembers what it was asked to embed."""

    def __init__(self, fail=False):
        self.seen, self.fail = [], fail

    def __call__(self, texts):
        if self.fail:
            raise OSError("no network")
        self.seen += texts
        return [b"\0\0\x80?" for _ in texts]


class Vectors(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        only_catalog(self, t.name)
        self.src, self.out, self.cache = (Path(t.name) / n for n in ("c.json", "i.db", "v.db"))
        self.src.write_text(json.dumps(CATALOG))

    def count(self):
        db = index.connect(self.out)
        try:
            return db.execute("select count(*) from vectors").fetchone()[0]
        finally:
            db.close()

    def add(self, embedder):
        return index.add_vectors(self.src, self.out, self.cache, embedder)

    def test_every_entry_and_category_gets_a_vector_and_a_quick_build_keeps_them(self):
        self.assertEqual(self.add(Embedder()), 6)
        index.build(self.src, self.out)
        self.assertEqual(self.count(), 6)

    def test_a_catalog_change_embeds_only_what_is_new(self):
        self.add(Embedder())
        changed = json.loads(json.dumps(CATALOG))
        changed["Vision"]["Object detection"]["entries"].append({"name": "Finder", "does": "finds things"})
        self.src.write_text(json.dumps(changed))
        again = Embedder()
        self.assertEqual(self.add(again), 1)
        self.assertEqual(len(again.seen), 1)
        self.assertIn("Finder", again.seen[0])
        self.assertEqual(self.count(), 7)

    def test_temporary_files_from_a_session_that_ended_mid_build_are_removed(self):
        index.build(self.src, self.out)
        old = self.out.with_suffix(".999999.vtmp")
        old.write_bytes(b"x")
        os.utime(old, (0, 0))
        fresh = self.out.with_suffix(".999998.vtmp")
        fresh.write_bytes(b"x")   # another server may be writing this one right now
        self.add(Embedder())
        self.assertEqual((old.exists(), fresh.exists()), (False, True))

    def test_a_failed_model_leaves_the_keyword_index_working(self):
        index.build(self.src, self.out)
        with self.assertRaises(OSError):
            self.add(Embedder(fail=True))
        self.assertEqual(self.count(), 0)
        db = index.connect(self.out)
        self.assertTrue(search.search(db, "transcribes audio", mode="keyword"))
        db.close()

    def test_background_build_reports_its_state_and_stays_off_stdout(self):
        job = index.Vectors(self.src, self.out, self.cache, Embedder())
        said = io.StringIO()
        with redirect_stdout(said):
            job.ensure()
            job.wait()
        self.assertEqual((job.status(), self.count(), said.getvalue()), (None, 6, ""))

    def test_background_failure_is_reported_once_and_not_retried(self):
        broken = Embedder(fail=True)
        job = index.Vectors(self.src, self.out, self.cache, broken)
        job.ensure()
        job.wait()
        self.assertEqual(job.status(), "unavailable: no network")
        first = job.thread
        job.ensure()
        self.assertIs(job.thread, first)

    def test_the_map_lists_every_category_with_its_id(self):
        db = index.connect(index.build(self.src, self.out))
        got = search.category_map(db)
        db.close()
        self.assertEqual(got, {"total_categories": 2, "families": {"Speech": ["1 Speech to text"], "Vision": ["2 Object detection"]}})


class DesignScore(unittest.TestCase):
    def test_counts_the_steps_whose_categories_were_reached(self):
        import evaluate
        item = {"q": "x", "needs": [["Speech to"], ["Object det", "nothing"], ["Absent"]]}
        self.assertEqual(evaluate.steps_covered(item, ["Speech to text", "Object detection"]), 2)


class Size(unittest.TestCase):
    """A reply too large for the client is saved to a file, and the agent greps the file instead of reading it."""

    def test_every_category_in_the_real_catalog_fits_in_one_reply(self):
        with tempfile.TemporaryDirectory() as d:
            db = index.connect(index.build(path=Path(d) / "i.db"))
            ids = [r[0] for r in db.execute("select id from categories")]
            sizes = [len(json.dumps(search.category_brief(db, i), ensure_ascii=False)) for i in ids]
            db.close()
        self.assertLess(max(sizes), 25000)

    def test_a_brief_row_keeps_what_a_choice_needs(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "c.json"
            src.write_text(json.dumps(CATALOG))
            db = index.connect(index.build(src, Path(d) / "i.db"))
            got = search.category_brief(db, 1)
            self.assertIsNone(search.category_brief(db, 99))
            db.close()
        self.assertEqual(got["entries"][0], {"name": "Tiny Whisper", "does": "transcribes audio", "footprint_gb": 1,
                                             "runs_on": ["cpu"], "licence": "MIT"})


if __name__ == "__main__":
    unittest.main()
