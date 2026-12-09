"""Unit tests for Pathwise calculations, roadmaps and resume file handling."""
from io import BytesIO
import unittest

from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

from app import (
    LEVELS,
    ROADMAP,
    TRACKS,
    calculate_skill_gaps,
    extract_resume,
    mask_personal_data,
    review_resume,
)


class UploadedFile:
    """Small stand-in for Streamlit's UploadedFile in unit tests."""

    def __init__(self, name: str, content: bytes):
        self.name = name
        self._content = content

    def getvalue(self) -> bytes:
        return self._content


def make_pdf_with_text(text: str) -> bytes:
    """Build a tiny in-memory PDF containing selectable text for extraction."""
    writer = PdfWriter()
    page = writer.add_blank_page(width=300, height=200)
    font = writer._add_object(DictionaryObject({
        NameObject("/Type"): NameObject("/Font"),
        NameObject("/Subtype"): NameObject("/Type1"),
        NameObject("/BaseFont"): NameObject("/Helvetica"),
    }))
    page[NameObject("/Resources")] = DictionaryObject({
        NameObject("/Font"): DictionaryObject({NameObject("/F1"): font})
    })
    content = DecodedStreamObject()
    safe_text = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    content.set_data(f"BT /F1 12 Tf 20 150 Td ({safe_text}) Tj ET".encode("ascii"))
    page[NameObject("/Contents")] = writer._add_object(content)
    output = BytesIO()
    writer.write(output)
    return output.getvalue()


class SkillGapTests(unittest.TestCase):
    def test_each_track_has_ten_skills_and_max_rating_reaches_100(self):
        for track, skills in TRACKS.items():
            self.assertEqual(len(skills), 10)
            ratings = {skill: 5 for skill, _, _ in skills}
            frame, readiness = calculate_skill_gaps(track, "Junior", ratings)
            self.assertEqual(len(frame), 10)
            self.assertEqual(readiness, 100)
            self.assertTrue((frame["Gap"] == 0).all())

    def test_gaps_and_readiness_are_bounded_for_each_level(self):
        for level in LEVELS:
            ratings = {skill: 1 for skill, _, _ in TRACKS["AI/ML"]}
            frame, readiness = calculate_skill_gaps("AI/ML", level, ratings)
            self.assertTrue((frame["Gap"] > 0).all())
            self.assertGreaterEqual(readiness, 0)
            self.assertLess(readiness, 100)

    def test_ratings_are_clamped_to_allowed_range(self):
        ratings = {skill: 99 for skill, _, _ in TRACKS["Cloud"]}
        frame, readiness = calculate_skill_gaps("Cloud", "Junior", ratings)
        self.assertEqual(readiness, 100)
        self.assertTrue((frame["Your rating"] == 5).all())


class RoadmapTests(unittest.TestCase):
    def test_every_track_has_four_weekly_goals_and_resources(self):
        for track in TRACKS:
            self.assertEqual(len(ROADMAP[track]), 4)
            for phase, goal, resource in ROADMAP[track]:
                self.assertTrue(phase.strip())
                self.assertTrue(goal.strip())
                self.assertTrue(resource.strip())


class ResumeTests(unittest.TestCase):
    def test_txt_upload_extracts_utf8_text(self):
        uploaded = UploadedFile("resume.txt", "Education\nPython developer".encode("utf-8"))
        self.assertEqual(extract_resume(uploaded), "Education\nPython developer")

    def test_pdf_upload_extracts_selectable_text(self):
        uploaded = UploadedFile("resume.pdf", make_pdf_with_text("Education Python"))
        self.assertIn("Education Python", extract_resume(uploaded))

    def test_invalid_file_extension_is_rejected(self):
        with self.assertRaises(ValueError):
            extract_resume(UploadedFile("resume.docx", b"not supported"))

    def test_malformed_pdf_raises_a_read_error(self):
        with self.assertRaises(Exception):
            extract_resume(UploadedFile("resume.pdf", b"not a PDF"))

    def test_empty_resume_has_zero_score_and_feedback(self):
        result = review_resume("")
        self.assertEqual(result["score"], 0)
        self.assertTrue(result["feedback"])

    def test_contact_details_are_masked_in_preview(self):
        safe = mask_personal_data("person@example.com +1 202-555-0144 https://example.org")
        self.assertNotIn("person@example.com", safe)
        self.assertNotIn("202-555-0144", safe)
        self.assertNotIn("https://example.org", safe)
        self.assertEqual(safe.count("["), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)

