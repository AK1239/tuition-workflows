"""What to build. Build with  python3 toolkit/topicnotes.py <this folder>"""
import notes

SUBJECT = "9702"
PAPERS = "~/Projects/Tuition/Physics/AS Level/Past Papers"
TITLE = "Topic title"
COURSE = "Cambridge International AS Level Physics 9702 · Topic N"
OUTPUT = "Physics/Topic title"            # folder under output/, also the PDF name
SUMMARY = notes.SUMMARY
SET_TITLES = {}                           # only when a section has more than one question set

SECTIONS = [
    dict(tag="4.3", title="Section title", notes=notes.N1, sets=["a"],
         can=["learning objective, as in the syllabus"]),
]
