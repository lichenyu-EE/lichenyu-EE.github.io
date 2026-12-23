"""Regenerate the four pages:  python build.py   (edit the text below, then rerun)."""
from pathlib import Path

NAV = [("index.html", "About"), ("research.html", "Research"),
       ("publications.html", "Publications"), ("experience.html", "Experience"),
       ("activities.html", "Activities")]
EMAIL = "ly6488@utexas.edu"
LINKS = [("Email", "mailto:" + EMAIL), ("LinkedIn", "https://www.linkedin.com/in/li-chen-yu-269214268/"),
         ("GitHub", "https://github.com/lichenyu-EE")]
ADVISOR = '<a href="https://www.ece.utexas.edu/people/faculty/yicheng-zhu">Prof. Yicheng Zhu</a>'

def entry(when, title, sub="", items=()):
    li = "".join(f"<li>{i}</li>" for i in items)
    return (f'<div class="entry"><div class="when">{when}</div><div><h3>{title}</h3>'
            + (f'<p class="sub">{sub}</p>' if sub else "") + (f"<ul>{li}</ul>" if li else "") + "</div></div>")

pages = {}
pages["index.html"] = f"""
<h1>Li-Chen Yu <span class="zh" lang="zh-Hant">于立宸</span></h1>
<p class="lead">Ph.D. student in Electrical and Computer Engineering, The University of Texas at Austin</p>
<div class="about">
<figure class="wide"><img src="photo.jpg" alt="Li-Chen Yu by a lake with Mount Fuji behind"><figcaption>{EMAIL}</figcaption></figure>
<p>Hello! I'm Li-Chen Yu, a first-year ECE Ph.D. student at the <a href="https://www.utexas.edu/">University of Texas at Austin</a>,
advised by {ADVISOR}. I received my B.S. degree in Electrical Engineering from National Taipei University of Technology in 2025,
advised by <a href="https://ee.ntut.edu.tw/p/404-1013-128620.php?Lang=en">Prof. Yu-Chen Liu</a>.</p>
<p>I am currently working on 12 V-to-1 V point-of-load converter and active power buffering design for data center power delivery.</p>
<p>If you have research opportunities or any ideas to discuss, feel free to reach out! Thanks for visiting!</p>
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
<a href="https://ieeexplore.ieee.org/document/10699398">[Link]</a></p>
<p class="sub">Team contributor, IEEE MagNet Challenge; results included in a paper led by Prof. Minjie Chen.</p>"""

pages["experience.html"] = "".join([
    "<h1>Experience</h1><h2>Education</h2>",
    entry("2026 – 2031", "Ph.D., Electrical and Computer Engineering", "The University of Texas at Austin (expected 2031)"),
    entry("2021 – 2025", "B.S., Electrical Engineering", "National Taipei University of Technology"),
    "<h2>Work</h2>",
    entry("Feb – Jun 2025", "Teaching Assistant", "Graduate course: Advanced Power Converter Design and Practices · Taipei Tech, Prof. Yu-Chen Liu",
          ["Lectures and labs on DC-DC converter design for 45+ graduate students"]),
    entry("Sep – Dec 2024", "RF/FPGA Hardware Intern", "WTG Technology, Taipei",
          ["Power-integrity filter design and hardware validation"]),
    "<h2>Honors</h2>",
    entry("", "Cockrell School of Engineering Multi-Year Fellowship", "UT Austin"),
    entry("2025", "Student Project Demonstration", "IEEE Energy Conversion Congress and Exposition (ECCE)"),
    entry("2024", "3rd Place", "IEEE International Future Energy Challenge"),
    entry("2024", "Academic Excellence Award", "Scholarship for the top 7% of students in the EE department"),
    entry("2023", "Honorable Participant", "IEEE PELS MagNet Challenge"),
    "<h2>Skills</h2><p><b>Design and simulation:</b> Altium Designer, PLECS, SIMPLIS, LTspice, PSIM, ADS, Cadence Virtuoso<br>"
    "<b>Programming:</b> Python, MATLAB/Simulink, TI C2000</p>",
])

COURSES = {
    "Power electronics (graduate)": "Advanced Power Converter Design and Practices (A+), Electronic Circuit Analysis and Design (A+)",
    "Power electronics (undergraduate)": "Power Electronics (A), Power Electronics Lab (A), Power Electronic Integrated Circuit Design (A+), "
        "Power Systems (A+), Electric Machinery II (A), Control System Lab (A+), Microprocessor Lab (A), "
        "Analog Integrated Circuit Design (A+), High Frequency Electronic Circuits (A)",
    "Cornerstone": "Engineering Mathematics I, II (A+), Linear Algebra (A), Electronics I, II (A), Electronics Lab I, II (A), "
        "Digital System (A+), Digital Logic Design Experiments (A+), Programming and Lab (A+), Physics Lab (A)",
}
pages["experience.html"] += "<h2>Selected Courses (Taipei Tech)</h2>" + "".join(
    f"<p><b>{k}:</b> {v}</p>" for k, v in COURSES.items())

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
    links = " · ".join(f'<a href="{u}">{t}</a>' for t, u in LINKS)
    Path(name).write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{"Li-Chen Yu" if name == "index.html" else title + " · Li-Chen Yu"}</title>
<meta name="description" content="Li-Chen Yu, Ph.D. student in power electronics at UT Austin">
<link rel="stylesheet" href="style.css">
<script>try{{var t=localStorage.theme;if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
<header><nav>{nav}<button id="theme" aria-label="Toggle dark mode">☾</button></nav></header>
<main>
{body}
</main>
<footer><p>{links}</p><p>© Li-Chen Yu</p></footer>
<script>
document.getElementById('theme').onclick=function(){{
  var r=document.documentElement, d=r.dataset.theme?r.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches;
  r.dataset.theme=d?'light':'dark'; try{{localStorage.theme=r.dataset.theme}}catch(e){{}}
}};
</script>
</body>
</html>
""", encoding="utf-8")
print("built", ", ".join(pages))
