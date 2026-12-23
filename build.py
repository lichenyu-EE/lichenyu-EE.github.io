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
<p>I am currently working on the control of point-of-load converter, active power buffering design, and integrated circuit (IC) design for data center power delivery.</p>
<p>If you have research opportunities or any ideas to discuss, feel free to reach out! Thanks for visiting!</p>
<h2>Research Interests</h2>
<ul>
<li>High-frequency power converters</li>
<li>Point-of-load power conversion</li>
<li>Active power buffering</li>
<li>Control and fast transient response</li>
<li>Power management integrated circuits (PMICs)</li>
<li>Switched-capacitor-based converter </li>
</ul>
</div>"""

LLC_INTRO = ['A high-efficiency, high power density 48\u202fV-to-6\u202fV 2\u202fkW 333A LLC resonant isolated converter is proposed for next-generation data center applications, where extreme current delivery and tight voltage regulation are essential.', 'The converter addresses key challenges—including a high step-down ratio, high output current, and high power density requirements—by employing Gallium Nitride (GaN) devices to reduce switching losses and enable high-frequency operation. An advanced quarter-turn planar transformer design, modeled using Ansys Maxwell, is implemented to minimize both copper and core losses while increasing current-handling capability. In addition, careful component selection and novel PCB winding design was proposed.']

def lab(name, role, when):
    return (f'<div class="lab"><div><h2>{name}</h2><p class="sub">{role}</p></div>'
            f'<span class="when">{when}</span></div>')

def card(title, venue, page, img, fit="contain", extra=""):
    return (f'<article class="card"><a class="thumb" href="{page}"><img class="{fit}" src="img/{img}" alt="{title}" loading="lazy"></a>'
            f'<div><h3>{title}</h3><p class="sub">{venue}</p>{extra}<p class="more"><a href="{page}">[Link]</a></p></div></article>')

def ongoing(*titles):
    return '<div class="ongoing">' + "".join(
        f'<article><span class="tag">Ongoing</span><h3>{t}</h3></article>' for t in titles) + "</div>"

ECCE = '<a href="https://www.ieee-ecce.org/2025/student-project-demonstrations/">ECCE</a>'
IFEC = '<a href="https://energychallenge.weebly.com/ifec-2024.html">IFEC</a>'
MAGNET = '<a href="https://www.princeton.edu/~minjie/magnet.html">MagNet Challenge</a>'
LLC = "2 kW 1 MHz 48-6 V 333 A LLC Resonant Converter for Data Center Application"
CLASSD = "Stereo Switch-Mode 405 W Class-D Power Amplifier"
CORE = "Core Loss Prediction Technique Using Machine Learning to Improve Accuracy"

IFEC_SPEC = ('<div class="spec"><p><b>Topic: Stereo Switch-mode Audio Power Amplifier</b><br>Preliminary Specifications:</p><ul>'
    '<li>Power Input: 48 V from a specified dc supply</li>'
    '<li>Power output: 135 W per channel, 3 channels</li>'
    '<li>Audio Input: Balanced analog from WAV files</li>'
    '<li>Judgment criteria will emphasize audio quality, distortion metrics, and frequency response. '
    'Efficiency, weight, and power density will also be scored.</li></ul></div>')

pages["research.html"] = "<h1>Research</h1>" + "".join([
    lab("University of Texas at Austin", "Graduate Research Assistant · Zhu Power Electronics Research Group", "Aug 2026 – Present"),
    ongoing("Active Power Buffer for AI Data Center", "V² Constant-On-Time Control for Series-Capacitor Buck Converters"),
    lab("National Taipei University of Technology", "Undergraduate Research Assistant · Energy Conversion and Intelligent Electronics Lab", "Apr 2023 – June 2026"),
    card(LLC, f"IEEE {ECCE} 2025 student project demonstration · Philadelphia", "llc.html", "llc5.jpg"),
    card(CLASSD, f"IEEE {IFEC} 2024 · University of Texas at Austin", "class-d.html", "class-d13.jpg", extra=IFEC_SPEC),
    card(CORE, f"2023 IEEE PELS – Google – Tesla – Princeton {MAGNET}", "core-loss.html", "core-loss1.jpg", "cover"),
])

# Project pages (ported from the old Google Sites)
def figs(prefix, items):
    return '<div class="figs">' + "".join(
        f'<figure><a href="img/{prefix}{i}.jpg"><img src="img/{prefix}{i}.jpg" alt="{c or prefix}" loading="lazy"></a>'
        + (f"<figcaption>{c}</figcaption>" if c else "") + "</figure>" for i, c in items) + "</div>"

BACK = '<p><a href="research.html">← Research</a></p>'
pages["llc.html"] = (BACK + f"<h1>{LLC}</h1><ul>" + "".join(f"<li>{t}</li>" for t in LLC_INTRO) + "</ul>"
    + figs("llc", [(3, "2 kW LLC module (front)"),
                   (5, "2 kW LLC module (front)"), (6, "2 kW LLC module (side)")])
    + "<h2>ECCE Student Project Demo, Philadelphia, PA</h2>" + figs("llc", [(i, "") for i in (7, 10, 12)]))

pages["class-d.html"] = (BACK + f"<h1>{CLASSD}</h1>"
    f'<p><a href="https://www.youtube.com/watch?v=Tz0DLULSJ_E">Video</a> · {IFEC} 2024</p>'
    + "<h2>Circuit Gallery (digital version)</h2>"
    + figs("class-d", [(2, "135 W bridge-tied-load module"), 
                       (4, "FPGA control board"), (5, "405 W power stage"), (6, "Audio processing circuit"),
                       (7, "Microcontroller panel circuit"), (13, "Digital version")])
    + "<h2>Circuit Gallery (analog version)</h2>"
    + figs("class-d", [(8, "405 W power stage"), (9, "48 V to ±36 V module"), 
                       (14, "Analog version")])
    + "<h2>Final Competition at UT Austin</h2>" + figs("class-d", [(i, "") for i in (15, 17, 20)]))

pages["core-loss.html"] = (BACK + f"<h1>{CORE}</h1>"
    '<p><a href="https://drive.google.com/file/d/1ff1rMboUlhCCMiGYKHPicsbRdlIGfAzt/view">NTUT MagNet report (PDF)</a></p>'
    + figs("core-loss", [(1, ""), (2, "")]))

pages["publications.html"] = """<h1>Publications</h1><h2>Journal</h2>
<p class="pub">“MagNet Challenge for Data-Driven Power Magnetics Modeling,” <em>IEEE Open Journal of Power Electronics</em>, 2024.
<a href="https://ieeexplore.ieee.org/document/10699398">[Link]</a></p>"""

def school(logo, degree, name, when):
    return (f'<div class="school"><img src="img/{logo}" alt="{name} logo"><div>'
            f'<p class="degree"><b>{name}</b> <span class="dates">{when}</span></p><p class="degree"><i>{degree}</i></p></div></div>')

def honors(rows):
    return '<ul class="honors">' + "".join(
        f'<li><span class="when">{y}</span><span><b>{t}</b>, {d}</span></li>' for y, t, d in rows) + "</ul>"

pages["education.html"] = "".join([
    "<h1>Education</h1>",
    school("school1.png", "Ph.D. Student in Electrical and Computer Engineering", "The University of Texas at Austin", "2026 – 2031 (expected)"),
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
    '<p class="degree"><b>IEEE International Future Energy Challenge (IFEC) 2025</b> <span class="dates">Taiwan</span></p>'
    '<p class="degree"><i>Team from KU Leuven, Belgium</i></p>'
    '<p class="links-line"><a href="https://energychallenge.weebly.com/ifec-2025.html">[Website]</a> '
    '<a href="https://www.youtube.com/watch?v=5abdtSbI_Eg&t=49s">[Video]</a></p>'
    + gallery([1, 2, 4], "IFEC 2025"))

for name, body in pages.items():
    title = dict(NAV).get(name) or body.split("<h1>")[1].split("</h1>")[0]
    section = name if name in dict(NAV) else "research.html"
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == section else ""}>{t}</a>' for h, t in NAV)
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
</body>
</html>
""", encoding="utf-8")
print("built", ", ".join(pages))
