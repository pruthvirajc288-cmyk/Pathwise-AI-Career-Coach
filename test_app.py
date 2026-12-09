"""Small standard-library tests for Pathwise's reusable calculations."""
import unittest

from app import TRACKS, calculate_skill_gaps, mask_personal_data, review_resume


class SkillGapTests(unittest.TestCase):
    def test_gap_rows_and_readiness_are_bounded(self):
        ratings = {skill: 5 for skill, _, _ in TRACKS["Full-Stack"]}
        frame, score = calculate_skill_gaps("Full-Stack", "Junior", ratings)
        self.assertEqual(len(frame), 10)
        self.assertEqual(score, 100)
        self.assertTrue((frame["Gap"] == 0).all())

    def test_low_ratings_have_gaps(self):
        ratings = {skill: 1 for skill, _, _ in TRACKS["AI/ML"]}
        frame, score = calculate_skill_gaps("AI/ML", "Senior", ratings)
        self.assertTrue((frame["Gap"] > 0).all())
        self.assertGreaterEqual(score, 0)
        self.assertLess(score, 100)


class ResumeTests(unittest.TestCase):
    def test_contact_details_are_masked(self):
        safe = mask_personal_data("mail me at person@example.com or +1 202-555-0144")
        self.assertNotIn("person@example.com", safe)
        self.assertIn("[EMAIL]", safe)
        self.assertIn("[PHONE]", safe)

    def test_empty_resume_returns_useful_suggestions(self):
        result = review_resume("")
        self.assertEqual(result["score"], 0)
        self.assertTrue(result["feedback"])


if __name__ == "__main__":
    unittest.main()

