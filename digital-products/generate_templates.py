#!/usr/bin/env python3
"""Generate 8 resume templates."""
import os

TEMPLATES = {
    "03-creative": {
        "title": "Creative Designer Resume",
        "style": "creative",
        "accent": "#ec4899",
        "font": "'Poppins', sans-serif",
    },
    "04-minimalist": {
        "title": "Minimalist Clean Resume",
        "style": "minimal",
        "accent": "#374151",
        "font": "'Inter', sans-serif",
    },
    "05-technical": {
        "title": "Tech/Engineering Resume",
        "style": "technical",
        "accent": "#0891b2",
        "font": "'SF Mono', 'Fira Code', monospace",
    },
    "06-modern-dark": {
        "title": "Modern Dark Resume",
        "style": "dark",
        "accent": "#f59e0b",
        "font": "'Inter', sans-serif",
    },
    "07-two-column": {
        "title": "Two-Column Resume",
        "style": "twocolumn",
        "accent": "#7c3aed",
        "font": "'Inter', sans-serif",
    },
    "08-academic": {
        "title": "Academic/Research Resume",
        "style": "academic",
        "accent": "#1e40af",
        "font": "'Georgia', serif",
    },
    "09-entry-level": {
        "title": "Entry Level Resume",
        "style": "entrylevel",
        "accent": "#059669",
        "font": "'Inter', sans-serif",
    },
    "10-infographic": {
        "title": "Infographic Skills Resume",
        "style": "infographic",
        "accent": "#dc2626",
        "font": "'Inter', sans-serif",
    },
}

for key, tmpl in TEMPLATES.items():
    filename = f"template-{key}.html"
    filepath = os.path.join("/home/edinsonmipc/business/digital-products/resumes", filename)
    
    if tmpl["style"] == "creative":
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tmpl['title']}</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: {tmpl['font']}; color: #1e293b; line-height: 1.6; background: #fdf2f8; padding: 40px; }}
.page {{ max-width: 800px; margin: 0 auto; background: white; padding: 48px; box-shadow: 0 4px 24px rgba(0,0,0,0.08); border-top: 6px solid {tmpl['accent']}; }}
.header {{ margin-bottom: 32px; }}
.header h1 {{ font-size: 36px; font-weight: 800; color: {tmpl['accent']}; letter-spacing: -0.5px; }}
.header .title {{ font-size: 16px; color: #64748b; font-weight: 600; margin-top: 4px; }}
.header .contact {{ font-size: 13px; color: #94a3b8; margin-top: 12px; display: flex; gap: 16px; flex-wrap: wrap; }}
.section {{ margin-bottom: 24px; }}
.section h2 {{ font-size: 15px; font-weight: 700; color: {tmpl['accent']}; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 12px; }}
.item {{ margin-bottom: 16px; padding-left: 16px; border-left: 3px solid #fce7f3; }}
.item-header {{ margin-bottom: 4px; }}
.item-header h3 {{ font-size: 15px; font-weight: 700; color: #0f172a; }}
.item-header .sub {{ font-size: 13px; color: {tmpl['accent']}; font-weight: 600; }}
.item-header .date {{ font-size: 12px; color: #94a3b8; }}
ul {{ padding-left: 20px; font-size: 13px; color: #475569; }}
li {{ margin-bottom: 4px; }}
.skills {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.skill {{ background: #fdf2f8; color: {tmpl['accent']}; padding: 6px 14px; border-radius: 999px; font-size: 12px; font-weight: 600; border: 1px solid #fbcfe8; }}
@media print {{ body {{ padding: 0; background: white; }} .page {{ box-shadow: none; padding: 40px; }} }}
</style>
</head>
<body>
<div class="page">
  <div class="header">
    <h1>YOUR NAME</h1>
    <div class="title">Creative Professional | Designer</div>
    <div class="contact"><span>📧 email@example.com</span><span>📱 (555) 123-4567</span><span>📍 City, State</span><span>🔗 portfolio.com</span></div>
  </div>
  <div class="section">
    <h2>Profile</h2>
    <p>Innovative creative professional with a passion for design thinking and user-centered solutions. Combines artistic vision with strategic mindset to deliver compelling visual experiences across digital and print media.</p>
  </div>
  <div class="section">
    <h2>Experience</h2>
    <div class="item">
      <div class="item-header"><h3>Senior Designer</h3><div class="sub">Creative Agency</div><div class="date">2021 — Present</div></div>
      <ul><li>Led design for 20+ major client campaigns</li><li>Increased client engagement by 40% through innovative visual strategies</li><li>Mentored junior design team of 4</li></ul>
    </div>
    <div class="item">
      <div class="item-header"><h3>Graphic Designer</h3><div class="sub">Design Studio</div><div class="date">2018 — 2021</div></div>
      <ul><li>Created visual assets for brand identities, social media, and print</li><li>Awarded "Best Design" at industry conference 2020</li></ul>
    </div>
  </div>
  <div class="section">
    <h2>Skills</h2>
    <div class="skills">
      <span class="skill">Adobe Creative Suite</span><span class="skill">Figma</span><span class="skill">UI/UX Design</span>
      <span class="skill">Typography</span><span class="skill">Brand Identity</span><span class="skill">Motion Design</span>
    </div>
  </div>
  <div class="section">
    <h2>Education</h2>
    <div class="item">
      <div class="item-header"><h3>BFA in Graphic Design</h3><div class="sub">School of Visual Arts</div><div class="date">2018</div></div>
    </div>
  </div>
</div>
</body>
</html>"""
    elif tmpl["style"] == "minimal":
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tmpl['title']}</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: {tmpl['font']}; color: #374151; line-height: 1.7; background: #f9fafb; padding: 40px; }}
.page {{ max-width: 780px; margin: 0 auto; background: white; padding: 64px; box-shadow: 0 2px 12px rgba(0,0,0,0.04); }}
.header {{ margin-bottom: 32px; }}
.header h1 {{ font-size: 28px; font-weight: 700; color: #111827; letter-spacing: 2px; text-transform: uppercase; }}
.header .title {{ font-size: 14px; color: #6b7280; margin-top: 4px; letter-spacing: 1px; }}
.header .contact {{ font-size: 12px; color: #9ca3af; margin-top: 12px; display: flex; gap: 20px; flex-wrap: wrap; }}
.section {{ margin-bottom: 28px; }}
.section h2 {{ font-size: 12px; font-weight: 600; color: #9ca3af; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 16px; }}
.item {{ margin-bottom: 20px; }}
.item-header {{ margin-bottom: 4px; }}
.item-header h3 {{ font-size: 15px; font-weight: 600; color: #111827; }}
.item-header .sub {{ font-size: 13px; color: #6b7280; }}
.item-header .date {{ font-size: 11px; color: #9ca3af; }}
ul {{ padding-left: 18px; font-size: 13px; color: #6b7280; }}
li {{ margin-bottom: 4px; }}
.skills {{ display: flex; flex-wrap: wrap; gap: 4px 16px; }}
.skill {{ font-size: 13px; color: #6b7280; }} .skill::before {{ content: "— "; }}
hr {{ border: none; border-top: 1px solid #f3f4f6; margin: 24px 0; }}
@media print {{ body {{ padding: 0; background: white; }} .page {{ box-shadow: none; padding: 56px; }} }}
</style>
</head>
<body>
<div class="page">
  <div class="header"><h1>YOUR NAME</h1><div class="title">Professional Title</div><div class="contact"><span>email@example.com</span><span>(555) 123-4567</span><span>City, State</span></div></div>
  <hr>
  <div class="section"><h2>Summary</h2><p>Detail-oriented professional with proven expertise in [field]. Committed to delivering high-quality results through strategic thinking and meticulous execution.</p></div>
  <div class="section"><h2>Experience</h2>
    <div class="item"><div class="item-header"><h3>Job Title</h3><div class="sub">Company Name</div><div class="date">2022 — Present</div></div><ul><li>Key accomplishment driving measurable impact</li><li>Improved processes resulting in 20% efficiency gain</li></ul></div>
    <div class="item"><div class="item-header"><h3>Previous Role</h3><div class="sub">Previous Company</div><div class="date">2019 — 2022</div></div><ul><li>Managed key projects from conception to delivery</li><li>Collaborated with cross-functional teams</li></ul></div>
  </div>
  <div class="section"><h2>Education</h2><div class="item"><div class="item-header"><h3>Degree</h3><div class="sub">University</div><div class="date">20XX</div></div></div></div>
  <div class="section"><h2>Skills</h2><div class="skills"><span class="skill">Skill One</span><span class="skill">Skill Two</span><span class="skill">Skill Three</span><span class="skill">Skill Four</span><span class="skill">Skill Five</span></div></div>
</div>
</body>
</html>"""
    elif tmpl["style"] == "technical":
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tmpl['title']}</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: {tmpl['font']}; color: #1e293b; line-height: 1.6; background: #ecfeff; padding: 40px; }}
.page {{ max-width: 800px; margin: 0 auto; background: white; padding: 48px; box-shadow: 0 4px 24px rgba(0,0,0,0.08); border: 1px solid #e2e8f0; }}
.header {{ margin-bottom: 32px; background: #ecfeff; padding: 24px; border-radius: 8px; }}
.header h1 {{ font-size: 28px; font-weight: 700; color: #155e75; }}
.header .title {{ font-size: 14px; color: {tmpl['accent']}; font-weight: 600; }}
.header .contact {{ font-size: 12px; color: #64748b; margin-top: 8px; display: flex; gap: 16px; flex-wrap: wrap; }}
.section {{ margin-bottom: 24px; }}
.section h2 {{ font-size: 14px; font-weight: 700; color: #155e75; margin-bottom: 12px; border-bottom: 2px solid #cffafe; padding-bottom: 6px; }}
.item {{ margin-bottom: 16px; }}
.item-header {{ margin-bottom: 4px; }}
.item-header h3 {{ font-size: 14px; font-weight: 700; color: #0f172a; }}
.item-header .sub {{ font-size: 13px; color: {tmpl['accent']}; }}
.item-header .date {{ font-size: 11px; color: #94a3b8; }}
ul {{ padding-left: 18px; font-size: 12px; color: #475569; }}
li {{ margin-bottom: 3px; }}
.skills {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.skill {{ background: #cffafe; color: #155e75; padding: 4px 10px; border-radius: 4px; font-size: 11px; font-weight: 600; font-family: 'SF Mono', monospace; }}
@media print {{ body {{ padding: 0; background: white; }} .page {{ box-shadow: none; }} }}
</style>
</head>
<body>
<div class="page">
  <div class="header"><h1>YOUR NAME</h1><div class="title">Software Engineer | Full-Stack Developer</div><div class="contact"><span>📧 email@example.com</span><span>📱 (555) 123-4567</span><span>💻 github.com/yourhandle</span><span>📍 Remote</span></div></div>
  <div class="section"><h2>Technical Summary</h2><p>Full-stack engineer with 5+ years building scalable web applications. Proficient in modern JavaScript frameworks, cloud infrastructure, and agile development methodologies.</p></div>
  <div class="section"><h2>Experience</h2>
    <div class="item"><div class="item-header"><h3>Senior Software Engineer</h3><div class="sub">Tech Company</div><div class="date">2021 — Present</div></div><ul><li>Architected microservices serving 1M+ daily requests</li><li>Reduced deployment time by 60% via CI/CD pipeline automation</li><li>Led migration from monolith to microservices architecture</li></ul></div>
    <div class="item"><div class="item-header"><h3>Software Engineer</h3><div class="sub">Startup</div><div class="date">2019 — 2021</div></div><ul><li>Built RESTful APIs serving 50K+ users</li><li>Implemented automated testing achieving 95% code coverage</li></ul></div>
  </div>
  <div class="section"><h2>Skills</h2><div class="skills"><span class="skill">Python</span><span class="skill">JavaScript</span><span class="skill">React</span><span class="skill">Node.js</span><span class="skill">AWS</span><span class="skill">Docker</span><span class="skill">PostgreSQL</span><span class="skill">GraphQL</span><span class="skill">TypeScript</span><span class="skill">Kubernetes</span></div></div>
  <div class="section"><h2>Education</h2><div class="item"><div class="item-header"><h3>B.S. Computer Science</h3><div class="sub">University</div><div class="date">20XX</div></div></div></div>
</div>
</body>
</html>"""
    elif tmpl["style"] == "dark":
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tmpl['title']}</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: {tmpl['font']}; line-height: 1.6; background: #f8fafc; padding: 40px; }}
.page {{ max-width: 800px; margin: 0 auto; background: #0f172a; padding: 48px; box-shadow: 0 4px 24px rgba(0,0,0,0.2); color: #e2e8f0; }}
.header {{ margin-bottom: 32px; }}
.header h1 {{ font-size: 32px; font-weight: 800; color: white; letter-spacing: -0.5px; }}
.header .title {{ font-size: 15px; color: {tmpl['accent']}; font-weight: 600; margin-top: 4px; }}
.header .contact {{ font-size: 12px; color: #64748b; margin-top: 10px; display: flex; gap: 16px; flex-wrap: wrap; }}
.section {{ margin-bottom: 24px; }}
.section h2 {{ font-size: 14px; font-weight: 700; color: {tmpl['accent']}; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 12px; border-bottom: 1px solid #1e293b; padding-bottom: 8px; }}
.item {{ margin-bottom: 16px; }}
.item-header {{ margin-bottom: 4px; }}
.item-header h3 {{ font-size: 15px; font-weight: 700; color: white; }}
.item-header .sub {{ font-size: 13px; color: {tmpl['accent']}; }}
.item-header .date {{ font-size: 11px; color: #475569; }}
ul {{ padding-left: 18px; font-size: 13px; color: #94a3b8; }}
li {{ margin-bottom: 4px; }}
.skills {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.skill {{ background: #1e293b; color: {tmpl['accent']}; padding: 4px 12px; border-radius: 999px; font-size: 11px; font-weight: 600; border: 1px solid #334155; }}
@media print {{ body {{ padding: 0; background: white; }} .page {{ box-shadow: none; }} }}
</style>
</head>
<body>
<div class="page">
  <div class="header"><h1>YOUR NAME</h1><div class="title">Professional Title</div><div class="contact"><span>📧 email@example.com</span><span>📱 (555) 123-4567</span><span>🔗 linkedin.com/in/yourprofile</span></div></div>
  <div class="section"><h2>About</h2><p>Strategic professional with a track record of delivering measurable results. Passionate about innovation, collaboration, and continuous improvement.</p></div>
  <div class="section"><h2>Experience</h2>
    <div class="item"><div class="item-header"><h3>Job Title</h3><div class="sub">Company</div><div class="date">2021 — Present</div></div><ul><li>Key achievement with measurable outcomes</li><li>Led initiatives resulting in 35% improvement</li></ul></div>
    <div class="item"><div class="item-header"><h3>Previous Role</h3><div class="sub">Previous Company</div><div class="date">2018 — 2021</div></div><ul><li>Managed strategic projects and teams</li></ul></div>
  </div>
  <div class="section"><h2>Education</h2><div class="item"><div class="item-header"><h3>Degree</h3><div class="sub">University</div><div class="date">20XX</div></div></div></div>
  <div class="section"><h2>Skills</h2><div class="skills"><span class="skill">Leadership</span><span class="skill">Strategy</span><span class="skill">Project Management</span><span class="skill">Analytics</span><span class="skill">Communication</span></div></div>
</div>
</body>
</html>"""
    elif tmpl["style"] == "twocolumn":
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tmpl['title']}</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: {tmpl['font']}; color: #1e293b; line-height: 1.6; background: #f5f3ff; padding: 40px; }}
.page {{ max-width: 800px; margin: 0 auto; background: white; box-shadow: 0 4px 24px rgba(0,0,0,0.08); display: flex; }}
.sidebar {{ width: 35%; background: {tmpl['accent']}; padding: 32px 24px; color: white; }}
.main {{ width: 65%; padding: 40px 32px; }}
.sidebar h1 {{ font-size: 24px; font-weight: 800; margin-bottom: 4px; line-height: 1.2; }}
.sidebar .title {{ font-size: 13px; opacity: 0.8; margin-bottom: 24px; }}
.sidebar .contact {{ font-size: 12px; }} .sidebar .contact div {{ margin-bottom: 8px; }}
.sidebar .section {{ margin-bottom: 24px; }}
.sidebar .section h2 {{ font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 12px; opacity: 0.8; border-bottom: 1px solid rgba(255,255,255,0.2); padding-bottom: 6px; }}
.sidebar .skill {{ font-size: 12px; margin-bottom: 6px; }}
.main .section {{ margin-bottom: 24px; }}
.main .section h2 {{ font-size: 13px; font-weight: 700; color: {tmpl['accent']}; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 12px; border-bottom: 2px solid #f3e8ff; padding-bottom: 6px; }}
.main .item {{ margin-bottom: 14px; }}
.main .item-header h3 {{ font-size: 14px; font-weight: 700; color: #0f172a; }}
.main .item-header .sub {{ font-size: 12px; color: {tmpl['accent']}; }}
.main .item-header .date {{ font-size: 11px; color: #94a3b8; }}
.main ul {{ padding-left: 16px; font-size: 12px; color: #475569; }}
.main li {{ margin-bottom: 3px; }}
@media print {{ body {{ padding: 0; background: white; }} .page {{ box-shadow: none; }} }}
</style>
</head>
<body>
<div class="page">
  <div class="sidebar">
    <h1>YOUR<br>NAME</h1>
    <div class="title">Professional Title</div>
    <div class="section"><h2>Contact</h2><div class="contact"><div>📧 email@example.com</div><div>📱 (555) 123-4567</div><div>📍 City, State</div><div>🔗 linkedin.com/in/you</div></div></div>
    <div class="section"><h2>Skills</h2><div class="skill">• Skill One</div><div class="skill">• Skill Two</div><div class="skill">• Skill Three</div><div class="skill">• Skill Four</div><div class="skill">• Skill Five</div><div class="skill">• Skill Six</div></div>
    <div class="section"><h2>Languages</h2><div class="skill">English (Native)</div><div class="skill">Spanish (Fluent)</div></div>
  </div>
  <div class="main">
    <div class="section"><h2>Summary</h2><p style="font-size:13px;color:#475569;">Results-driven professional with expertise in delivering high-impact solutions across multiple domains.</p></div>
    <div class="section"><h2>Experience</h2>
      <div class="item"><div class="item-header"><h3>Job Title</h3><div class="sub">Company | <span class="date">2021 — Present</span></div></div><ul><li>Key accomplishment</li><li>Drove measurable improvements</li></ul></div>
      <div class="item"><div class="item-header"><h3>Previous Role</h3><div class="sub">Company | <span class="date">2018 — 2021</span></div></div><ul><li>Led successful initiatives</li></ul></div>
    </div>
    <div class="section"><h2>Education</h2><div class="item"><div class="item-header"><h3>Degree</h3><div class="sub">University | <span class="date">20XX</span></div></div></div></div>
  </div>
</div>
</body>
</html>"""
    elif tmpl["style"] == "academic":
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tmpl['title']}</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: {tmpl['font']}; color: #1e293b; line-height: 1.7; background: #eff6ff; padding: 40px; }}
.page {{ max-width: 800px; margin: 0 auto; background: white; padding: 56px; box-shadow: 0 4px 24px rgba(0,0,0,0.06); }}
.header {{ text-align: center; margin-bottom: 36px; padding-bottom: 24px; border-bottom: 1px solid #dbeafe; }}
.header h1 {{ font-size: 30px; font-weight: 700; color: #1e3a5f; }}
.header .title {{ font-size: 15px; color: #3b82f6; font-style: italic; margin-top: 6px; }}
.header .contact {{ font-size: 12px; color: #64748b; margin-top: 10px; display: flex; justify-content: center; gap: 20px; flex-wrap: wrap; }}
.section {{ margin-bottom: 28px; }}
.section h2 {{ font-size: 14px; font-weight: 700; color: #1e3a5f; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 14px; border-bottom: 1px solid #dbeafe; padding-bottom: 6px; }}
.item {{ margin-bottom: 16px; }}
.item-header {{ margin-bottom: 2px; }}
.item-header h3 {{ font-size: 15px; font-weight: 700; color: #0f172a; }}
.item-header .sub {{ font-size: 13px; color: #3b82f6; font-style: italic; }}
.item-header .date {{ font-size: 12px; color: #94a3b8; }}
p {{ font-size: 13px; color: #475569; }}
ul {{ padding-left: 18px; font-size: 13px; color: #475569; }}
li {{ margin-bottom: 4px; }}
.publications {{ font-size: 13px; color: #475569; }}
.publications .pub {{ margin-bottom: 8px; padding-left: 16px; text-indent: -16px; }}
@media print {{ body {{ padding: 0; background: white; }} .page {{ box-shadow: none; }} }}
</style>
</head>
<body>
<div class="page">
  <div class="header"><h1>YOUR NAME, Ph.D.</h1><div class="title">Professor | Researcher | Field of Study</div><div class="contact"><span>📧 email@university.edu</span><span>🔗 scholar.google.com/yourprofile</span><span>📍 Institution Name</span></div></div>
  <div class="section"><h2>Research Interests</h2><p>Machine Learning, Natural Language Processing, Computational Linguistics, Artificial Intelligence Ethics, Data Science</p></div>
  <div class="section"><h2>Education</h2>
    <div class="item"><div class="item-header"><h3>Ph.D. in Computer Science</h3><div class="sub">University Name</div><div class="date">20XX — 20XX</div></div><p>Dissertation: "Title of Dissertation"<br>Advisor: Professor Name</p></div>
    <div class="item"><div class="item-header"><h3>M.S. in Computer Science</h3><div class="sub">University Name</div><div class="date">20XX — 20XX</div></div></div>
    <div class="item"><div class="item-header"><h3>B.S. in Computer Science</h3><div class="sub">University Name</div><div class="date">20XX — 20XX</div></div></div>
  </div>
  <div class="section"><h2>Selected Publications</h2>
    <div class="publications">
      <div class="pub">[1] Your Name et al. (20XX). "Title of Paper." <i>Journal Name</i>, Vol. X, pp. XX-XX.</div>
      <div class="pub">[2] Your Name et al. (20XX). "Title of Conference Paper." <i>Proceedings of Conference</i>, pp. XX-XX.</div>
      <div class="pub">[3] Your Name et al. (20XX). "Title of Another Paper." <i>Journal Name</i>, Vol. X, pp. XX-XX.</div>
    </div>
  </div>
  <div class="section"><h2>Teaching Experience</h2>
    <div class="item"><div class="item-header"><h3>Course Name</h3><div class="sub">University</div><div class="date">20XX — Present</div></div><p>Undergraduate/Graduate level course. Enrollment: X students per semester.</p></div>
  </div>
  <div class="section"><h2>Awards & Honors</h2><ul><li>Best Paper Award, Conference Name (20XX)</li><li>Research Grant, Funding Agency ($XXX,XXX)</li></ul></div>
</div>
</body>
</html>"""
    elif tmpl["style"] == "entrylevel":
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tmpl['title']}</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: {tmpl['font']}; color: #1e293b; line-height: 1.6; background: #f0fdf4; padding: 40px; }}
.page {{ max-width: 800px; margin: 0 auto; background: white; padding: 48px; box-shadow: 0 4px 24px rgba(0,0,0,0.06); }}
.header {{ margin-bottom: 28px; }}
.header h1 {{ font-size: 30px; font-weight: 800; color: #065f46; }}
.header .title {{ font-size: 15px; color: {tmpl['accent']}; font-weight: 600; margin-top: 4px; }}
.header .contact {{ font-size: 13px; color: #64748b; margin-top: 10px; display: flex; gap: 16px; flex-wrap: wrap; }}
.section {{ margin-bottom: 24px; }}
.section h2 {{ font-size: 14px; font-weight: 700; color: #065f46; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 12px; display: flex; align-items: center; gap: 8px; }}
.section h2::before {{ content: "▸"; color: {tmpl['accent']}; }}
.item {{ margin-bottom: 16px; padding: 12px; background: #f0fdf4; border-radius: 8px; }}
.item-header {{ margin-bottom: 4px; }}
.item-header h3 {{ font-size: 14px; font-weight: 700; color: #0f172a; }}
.item-header .sub {{ font-size: 13px; color: {tmpl['accent']}; }}
.item-header .date {{ font-size: 11px; color: #94a3b8; }}
ul {{ padding-left: 16px; font-size: 12px; color: #475569; }}
li {{ margin-bottom: 3px; }}
.skills {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.skill {{ background: #d1fae5; color: #065f46; padding: 4px 12px; border-radius: 999px; font-size: 11px; font-weight: 600; }}
.project {{ padding: 12px; background: white; border: 1px solid #d1fae5; border-radius: 8px; margin-bottom: 12px; }}
@media print {{ body {{ padding: 0; background: white; }} .page {{ box-shadow: none; }} }}
</style>
</head>
<body>
<div class="page">
  <div class="header"><h1>YOUR NAME</h1><div class="title">Recent Graduate | Aspiring Professional</div><div class="contact"><span>📧 email@example.com</span><span>📱 (555) 123-4567</span><span>🔗 linkedin.com/in/yourprofile</span><span>📍 City, State</span></div></div>
  <div class="section"><h2>Objective</h2><p>Motivated recent graduate with a degree in [Field] seeking an entry-level position at [Company Type]. Eager to apply strong [Key Skills] skills and contribute to team success while developing professional expertise.</p></div>
  <div class="section"><h2>Education</h2>
    <div class="item"><div class="item-header"><h3>Degree Name</h3><div class="sub">University Name</div><div class="date">Graduated May 20XX</div></div><ul><li>GPA: X.XX/4.0</li><li>Dean's List: All Semesters</li><li>Relevant Coursework: Subject 1, Subject 2, Subject 3, Subject 4</li></ul></div>
  </div>
  <div class="section"><h2>Projects</h2>
    <div class="project"><div class="item-header"><h3>Project Name</h3><div class="date">20XX</div></div><ul><li>Built using [technologies]</li><li>Implemented [feature] resulting in [outcome]</li><li>Available at: github.com/yourhandle/project</li></ul></div>
    <div class="project"><div class="item-header"><h3>Capstone Project</h3><div class="date">20XX</div></div><ul><li>Team project addressing [problem]</li><li>Presented to faculty and industry partners</li></ul></div>
  </div>
  <div class="section"><h2>Skills</h2><div class="skills"><span class="skill">Skill 1</span><span class="skill">Skill 2</span><span class="skill">Skill 3</span><span class="skill">Skill 4</span><span class="skill">Skill 5</span><span class="skill">Microsoft Office</span></div></div>
  <div class="section"><h2>Experience</h2><div class="item"><div class="item-header"><h3>Intern</h3><div class="sub">Company Name</div><div class="date">Summer 20XX</div></div><ul><li>Assisted with key projects and daily operations</li><li>Developed skills in [area]</li></ul></div></div>
</div>
</body>
</html>"""
    elif tmpl["style"] == "infographic":
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{tmpl['title']}</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: {tmpl['font']}; color: #1e293b; line-height: 1.5; background: #fef2f2; padding: 40px; }}
.page {{ max-width: 800px; margin: 0 auto; background: white; padding: 40px; box-shadow: 0 4px 24px rgba(0,0,0,0.08); }}
.header {{ text-align: center; margin-bottom: 32px; background: linear-gradient(135deg, {tmpl['accent']}, #f97316); padding: 32px; border-radius: 12px; color: white; }}
.header h1 {{ font-size: 32px; font-weight: 900; letter-spacing: -0.5px; }}
.header .title {{ font-size: 15px; opacity: 0.9; margin-top: 4px; }}
.header .contact {{ font-size: 12px; opacity: 0.8; margin-top: 12px; display: flex; justify-content: center; gap: 20px; flex-wrap: wrap; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 24px; }}
.card {{ background: #f8fafc; border-radius: 12px; padding: 20px; border: 1px solid #e2e8f0; }}
.card h3 {{ font-size: 12px; font-weight: 700; color: {tmpl['accent']}; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 12px; }}
.card-full {{ grid-column: 1 / -1; }}
.skill-bar {{ margin-bottom: 10px; }}
.skill-bar .label {{ font-size: 12px; font-weight: 600; color: #374151; margin-bottom: 4px; }}
.skill-bar .bar {{ height: 8px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }}
.skill-bar .fill {{ height: 100%; background: linear-gradient(90deg, {tmpl['accent']}, #f97316); border-radius: 999px; width: 90%; }}
.skill-bar .fill.w80 {{ width: 80%; }} .skill-bar .fill.w70 {{ width: 70%; }} .skill-bar .fill.w85 {{ width: 85%; }}
.item {{ margin-bottom: 12px; }}
.item h4 {{ font-size: 13px; font-weight: 700; color: #0f172a; }}
.item .meta {{ font-size: 11px; color: {tmpl['accent']}; }}
.item .date {{ font-size: 10px; color: #94a3b8; }}
.item p {{ font-size: 11px; color: #475569; margin-top: 2px; }}
ul {{ padding-left: 16px; font-size: 11px; color: #475569; }}
li {{ margin-bottom: 2px; }}
.tags {{ display: flex; flex-wrap: wrap; gap: 4px; margin-top: 8px; }}
.tag {{ background: #fee2e2; color: {tmpl['accent']}; padding: 2px 8px; border-radius: 999px; font-size: 10px; font-weight: 600; }}
@media print {{ body {{ padding: 0; background: white; }} .page {{ box-shadow: none; }} .header {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }} }}
</style>
</head>
<body>
<div class="page">
  <div class="header"><h1>YOUR NAME</h1><div class="title">Professional Title | [Field]</div><div class="contact"><span>📧 email@example.com</span><span>📱 (555) 123-4567</span><span>🔗 linkedin.com/in/yourprofile</span></div></div>
  <div class="grid">
    <div class="card">
      <h3>About Me</h3>
      <p style="font-size:12px;color:#475569;">Passionate professional with X+ years of experience. Known for delivering results through strategic thinking and collaborative leadership.</p>
    </div>
    <div class="card">
      <h3>Top Skills</h3>
      <div class="skill-bar"><div class="label">Leadership</div><div class="bar"><div class="fill" style="width:95%"></div></div></div>
      <div class="skill-bar"><div class="label">Project Management</div><div class="bar"><div class="fill w85"></div></div></div>
      <div class="skill-bar"><div class="label">Communication</div><div class="bar"><div class="fill w90"></div></div></div>
      <div class="skill-bar"><div class="label">Data Analysis</div><div class="bar"><div class="fill w80"></div></div></div>
    </div>
    <div class="card">
      <h3>Experience</h3>
      <div class="item"><h4>Job Title</h4><div class="meta">Company Name</div><div class="date">2021 — Present</div><p>Led key initiatives delivering measurable impact.</p></div>
      <div class="item"><h4>Previous Role</h4><div class="meta">Previous Company</div><div class="date">2018 — 2021</div><p>Managed strategic projects and teams.</p></div>
    </div>
    <div class="card">
      <h3>Education</h3>
      <div class="item"><h4>Degree Name</h4><div class="meta">University</div><div class="date">20XX</div></div>
    </div>
    <div class="card card-full">
      <h3>Technical Skills</h3>
      <div class="tags">
        <span class="tag">Skill 1</span><span class="tag">Skill 2</span><span class="tag">Skill 3</span>
        <span class="tag">Skill 4</span><span class="tag">Skill 5</span><span class="tag">Skill 6</span>
        <span class="tag">Skill 7</span><span class="tag">Skill 8</span><span class="tag">Skill 9</span>
      </div>
    </div>
  </div>
</div>
</body>
</html>"""
    
    with open(filepath, 'w') as f:
        f.write(html)
    print(f"Created: {filename}")

print("All 8 templates generated successfully!")
