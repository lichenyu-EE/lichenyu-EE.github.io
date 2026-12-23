"""Regenerate the four pages:  python build.py   (edit the text below, then rerun)."""
import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)   # always write next to this file, wherever it is run from

NAV = [("index.html", "About"), ("education.html", "Education"), ("research.html", "Research"),
       ("publications.html", "Publications"), ("activities.html", "Activities")]
EMAIL = "ly6488@utexas.edu"
LINKS = [("Email", "mailto:" + EMAIL), ("LinkedIn", "https://www.linkedin.com/in/li-chen-yu-269214268/"),
         ("GitHub", "https://github.com/lichenyu-EE")]
ADVISOR = '<a href="https://www.ece.utexas.edu/people/faculty/yicheng-zhu">Prof. Yicheng Zhu</a>'

def icon(d, fill=True):
    paint = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"'
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" {paint}><path d="{d}"/></svg>'

ICONS = {
    "Location": icon("M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z"),
    "Email": icon("M3 5h18v14H3zM3 6l9 7 9-7", fill=False),
    "LinkedIn": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="#0a66c2"><path fill-rule="evenodd" d="M22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0zM7.12 20.45H3.56V9h3.56zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.36V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46z"/></svg>',
    "GitHub": icon("M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.57.1.79-.25.79-.55v-2.15c-3.2.7-3.87-1.36-3.87-1.36-.52-1.33-1.28-1.68-1.28-1.68-1.04-.72.08-.7.08-.7 1.15.08 1.76 1.18 1.76 1.18 1.03 1.76 2.69 1.25 3.35.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.28 1.18-3.09-.12-.29-.51-1.46.11-3.05 0 0 .97-.31 3.16 1.18a11 11 0 0 1 5.76 0c2.2-1.49 3.16-1.18 3.16-1.18.63 1.59.23 2.76.11 3.05.74.81 1.18 1.83 1.18 3.09 0 4.42-2.69 5.39-5.26 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.66.8.55A11.5 11.5 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"),
}

def entry(when, title, sub="", items=()):
    li = "".join(f"<li>{i}</li>" for i in items)
    return (f'<div class="entry"><div class="when">{when}</div><div><h3>{title}</h3>'
            + (f'<p class="sub">{sub}</p>' if sub else "") + (f"<ul>{li}</ul>" if li else "") + "</div></div>")

info = [("Location", "Austin, TX", None), ("Email", EMAIL, LINKS[0][1]),
        ("LinkedIn", "LinkedIn", LINKS[1][1]), ("GitHub", "GitHub", LINKS[2][1])]
PROFILE = '<ul class="profile">' + "".join(
    "<li>" + (f'<a href="{u}">{ICONS[k]}<span>{t}</span></a>' if u else f"{ICONS[k]}<span>{t}</span>") + "</li>"
    for k, t, u in info) + "</ul>"

pages = {}
pages["index.html"] = f"""
<h1>Li-Chen Yu</h1>
<p class="lead">Ph.D. student in Electrical and Computer Engineering, The University of Texas at Austin</p>
<div class="about">
<figure class="wide"><img src="photo.jpg" alt="Li-Chen Yu by a lake with Mount Fuji behind">{PROFILE}</figure>
<p>Hello! I'm Li-Chen Yu, a first-year ECE Ph.D. student at the <a href="https://www.utexas.edu/">University of Texas at Austin</a>,
advised by {ADVISOR}. I received my B.S. degree in Electrical Engineering from National Taipei University of Technology in 2025,
advised by <a href="https://ee.ntut.edu.tw/p/404-1013-128620.php?Lang=en">Prof. Yu-Chen Liu</a>.</p>
<p>I am currently working on 12 V-to-1 V point-of-load converter and active power buffering design for data center power delivery.</p>
<p>If you have research opportunities or any ideas to discuss, feel free to reach out! Thanks for visiting!</p>
<h2>Research Interests</h2>
<ul>
<li>High-frequency power converters</li>
<li>48 V-to-1 V point-of-load power conversion</li>
<li>Power buffers</li>
<li>Control techniques</li>
<li>Power management integrated circuits (PMICs)</li>
<li>Switched-capacitor converter design and implementation</li>
</ul>
</div>"""

pages["research.html"] = "<h1>Research Experience</h1>" + "".join([
    entry("2026 – Present", "Power delivery for data centers", "UT Austin",
          ["12 V-to-1 V point-of-load converter design", "Active power buffering design"]),
    entry("2023 – 2026", "2 kW 1 MHz 48–6 V 333 A LLC resonant converter for data center applications",
          'ECIE Lab, Taipei Tech · <a href="https://www.ieee-ecce.org/2025/student-project-demonstrations/">IEEE ECCE 2025</a> student project demonstration, Philadelphia',
          ["Led converter design: ZVS modeling, loss analysis and planar magnetics layout",
           "Industry project supported by Monolithic Power Systems"]),
    entry("2024", "Stereo switch-mode 405 W class-D power amplifier",
          '<a href="https://energychallenge.weebly.com/ifec-2024.html">IEEE International Future Energy Challenge 2024</a>, UT Austin',
          ["135 W bridge-tied-load stage on a 6-layer PCB with 95% peak efficiency", "3rd place at the international final"]),
    entry("2023", "Core-loss prediction using machine learning",
          '<a href="https://www.princeton.edu/~minjie/magnet.html">IEEE PELS–Google–Tesla–Princeton MagNet Challenge</a>',
          ["Neural-network core-loss model with Optuna tuning and transfer learning for limited data"]),
])

pages["publications.html"] = """<h1>Publications</h1><h2>Journal</h2>
<p>“MagNet Challenge for Data-Driven Power Magnetics Modeling,” <em>IEEE Open Journal of Power Electronics</em>, 2024.
<a href="https://ieeexplore.ieee.org/document/10699398">[Link]</a></p>"""

def school(logo, degree, name, when):
    return (f'<div class="school"><img src="img/{logo}" alt="{name} logo"><div>'
            f'<h3>{degree}</h3><p class="sub">{name} · {when}</p></div></div>')

def honors(rows):
    return '<ul class="honors">' + "".join(
        f'<li><span class="when">{y}</span><span><b>{t}</b>, {d}</span></li>' for y, t, d in rows) + "</ul>"

pages["education.html"] = "".join([
    "<h1>Education</h1>",
    school("school1.png", "Ph.D. in Electrical and Computer Engineering", "The University of Texas at Austin", "2026 – 2031 (expected)"),
    school("school2.png", "B.S. in Electrical Engineering", "National Taipei University of Technology", "2021 – 2025"),
    "<h2>Honors</h2>",
    honors([
        ("2026", "Cockrell School of Engineering Multi-Year Fellowship", "UT Austin"),
        ("2025", "Student Project Demonstration", "IEEE Energy Conversion Congress and Exposition (ECCE)"),
        ("2024", "3rd Place", "IEEE International Future Energy Challenge"),
        ("2024", "Academic Excellence Award", "scholarship for the top 7% of students in the EE department"),
        ("2023", "Honorable Participant", "IEEE PELS MagNet Challenge"),
    ]),
])


def gallery(nums, alt):
    return '<div class="gallery">' + "".join(
        f'<a href="img/activities{i}.jpg"><img src="img/activities{i}.jpg" alt="{alt}" loading="lazy"></a>' for i in nums) + "</div>"

pages["activities.html"] = ("<h1>Activities</h1><h2>Volunteer</h2>"
    '<p><a href="https://energychallenge.weebly.com/ifec-2025.html">2025 IEEE International Future Energy Challenge (IFEC)</a>, Taiwan. '
    'Team from KU Leuven, Belgium. <a href="https://www.youtube.com/watch?v=5abdtSbI_Eg&t=49s">Video</a></p>'
    + gallery(range(1, 6), "IFEC 2025") + "<h2>President, NTUT Cycling Club</h2>" + gallery(range(6, 10), "NTUT Cycling Club"))

for name, body in pages.items():
    title = dict(NAV)[name]
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == name else ""}>{t}</a>' for h, t in NAV)
    links = "".join(f'<a href="{u}">{ICONS[t]}<span>{t}</span></a>' for t, u in LINKS)
    Path(name).write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{"Li-Chen Yu" if name == "index.html" else title + " · Li-Chen Yu"}</title>
<meta name="description" content="Li-Chen Yu, Ph.D. student in power electronics at UT Austin">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><nav>{nav}</nav></header>
<main>
{body}
</main>
<footer>{"" if name == "index.html" else chr(60) + "p class=links>" + links + "</p>"}<p>© Li-Chen Yu</p></footer>
</body>
</html>
""", encoding="utf-8")
print("built", ", ".join(pages))
