from pathlib import Path
import xml.etree.ElementTree as ET

ns = "http://www.w3.org/2000/svg"
ET.register_namespace("", ns)
source = ET.parse("profile-3d-contrib/profile-night-view.svg")
# Keep only the daily columns, leaving out the generator's extra stats panels.
calendar = source.find(f"{{{ns}}}g")
assert calendar is not None and 360 <= len(calendar) <= 378, "Unexpected calendar layout"
calendar.set("transform", "matrix(1 -.32 0 .84 14 23)")
scene = ET.parse(".github/shark.svg")
scene.getroot().insert(2, calendar)
scene.write("reef.svg", encoding="utf-8")
