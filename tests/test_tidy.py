"""Notes the research passes left about their own work are reworded or dropped, the same way on every page."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import build_pages, tidy  # noqa: E402


class Placeholders(unittest.TestCase):
    def test_every_wording_of_no_thread_read_goes(self):
        for text in ("no thread read", "No thread read.", "No forum thread read for this entry.", "No community threads were read.",
                     "No threads found.", "Not checked.", "Not sampled in this sweep.", "Too new for community threads.",
                     "No practitioner reports found.", "New; no community discussion read yet.", "No dedicated community thread was read in this pass.",
                     "Web search was unavailable.", "Not researched this session.", "I found no forum threads.", "I did not read user threads."):
            self.assertEqual(tidy.people_say(text), "", text)

    def test_the_rest_of_the_note_stays(self):
        self.assertEqual(tidy.people_say("No thread read; the README warns users to pin versions."), "The README warns users to pin versions.")
        self.assertEqual(tidy.people_say("About 800 stars; no forum thread read."), "About 800 stars.")
        self.assertEqual(tidy.people_say("Hub downloads (370K) show it is used, but I read no forum threads about it."),
                         "Hub downloads (370K) show it is used.")
        self.assertEqual(tidy.people_say("~190 likes but no threads read."), "~190 likes.")
        self.assertEqual(tidy.people_say("No forum or issue thread read for this entry. General reputation or signal only: Used as a baseline."),
                         "Used as a baseline.")
        self.assertEqual(tidy.people_say('Most-commented GitHub issues (read this pass): "Cleanup code" (28 comments).'),
                         'Most-commented GitHub issues: "Cleanup code" (28 comments).')

    def test_real_reports_are_untouched(self):
        for text in ("Users report that the 4-bit build is slow on CPU.", "A Hacker News commenter says it replaced spaCy for them.",
                     "v2 replaced Spotify Basic Pitch; Linux binaries were listed as pending.", ""):
            self.assertEqual(tidy.people_say(text), text)

    def test_names_keep_their_case(self):
        self.assertEqual(tidy.people_say("No community discussion yet; audio.cpp's port notes a missing licence."),
                         "audio.cpp's port notes a missing licence.")


class FirstPerson(unittest.TestCase):
    def test_the_research_agent_becomes_the_research(self):
        self.assertEqual(tidy.text("I did not verify accuracy."), "The research did not verify accuracy.")
        self.assertEqual(tidy.text("Gated, so I could not read the card."), "Gated, so the research could not read the card.")
        self.assertEqual(tidy.text("The repository URL was not found, so I list no repo."),
                         "The repository URL was not found, so the research lists no repo.")

    def test_relative_clauses_and_estimates(self):
        self.assertEqual(tidy.text("No local path is documented on the repo page I opened."), "No local path is documented on the repo page opened.")
        self.assertEqual(tidy.text("Footprint is my estimate."), "Footprint is an estimate.")
        self.assertEqual(tidy.text("not stated in what I read"), "not stated in the sources checked")

    def test_quoted_words_are_someone_elses(self):
        for text in ("One commenter said it 'works way better than I expected'.", 'An issue asks "how do I fit a larger image?"',
                     "The usual answer to 'can I train splats on a Mac?'."):
            self.assertEqual(tidy.text(text), text)
            self.assertEqual(tidy.people_say(text), text)

    def test_category_text_loses_notes_about_unreachable_forums(self):
        gap = "No phone build exists. Reddit threads could not be read in this run. Licences were not confirmed in this pass."
        self.assertEqual(tidy.text(gap, category=True), "No phone build exists. Licences were not confirmed.")

    def test_idempotent(self):
        for text in ("No thread read; I found a paper on it.", "I only read the repo summary.", "Fine; no threads read."):
            once = tidy.people_say(text)
            self.assertEqual(tidy.people_say(once), once)


class Pages(unittest.TestCase):
    def test_an_entry_with_nothing_to_show_says_so_the_same_way(self):
        for e in ({"name": "M"}, {"name": "M", "people_say": "No forum thread read for this entry."}, {"name": "M", "people_say": "Not checked."}):
            self.assertIn(f"- **What people say:** {build_pages.NO_DISCUSSION}", build_pages.entry_block(e))

    def test_an_entry_with_links_does_not_claim_there_are_none(self):
        out = build_pages.entry_block({"name": "M", "people_say": "No thread read.", "found_links": ["https://news.ycombinator.com/item?id=1"]})
        self.assertNotIn(build_pages.NO_DISCUSSION, out)

    def test_first_person_never_reaches_a_page(self):
        out = build_pages.entry_block({"name": "M", "people_say": "Popular; I found no practitioner threads.", "weak_at": "I did not read the card."})
        self.assertNotIn(" I ", out)
        self.assertIn("**Research note (no link, unverified):** Popular.", out)


if __name__ == "__main__":
    unittest.main()
