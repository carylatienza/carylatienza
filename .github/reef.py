from pathlib import Path
import xml.etree.ElementTree as ET

ns = "http://www.w3.org/2000/svg"
ET.register_namespace("", ns)
source = ET.parse("profile-3d-contrib/profile-night-view.svg")
# Keep only the daily columns, leaving out the generator's extra stats panels.
calendar = source.find(f"{{{ns}}}g")
assert calendar is not None and 360 <= len(calendar) <= 378, "Unexpected calendar layout"
calendar.set("transform", "matrix(1 -.32 0 .84 14 23)")
palette = {
    "top":   ["#163965", "#196de0", "#0cafef", "#23dfec", "#a2fff0"],
    "left":  ["#102c52", "#1553b6", "#087ace", "#11afd0", "#4de8d9"],
    "right": ["#0a2044", "#103a8e", "#1255a8", "#1382ae", "#14b6be"],
}
for rect in calendar.iter(f"{{{ns}}}rect"):
    _, face, level = rect.attrib.pop("class").split("-")
    rect.set("fill", palette[face][int(level)])
scene = ET.parse(".github/shark.svg")
scene.getroot().insert(2, calendar)
scene.write("reef.svg", encoding="utf-8")
