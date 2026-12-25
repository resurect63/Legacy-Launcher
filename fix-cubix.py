from pathlib import Path
import re

root = Path(".")
html = root / "index.html"
js = root / "_next/static/chunks/pages/index-828921798beca686.js"
css = root / "_next/static/css/6443ec4ed970dd37.css"

s = html.read_text()

# Fix logo path
s = s.replace('src="/cubix.png"', 'src="./cubix.png"')

# Fix Next.js image loader for GitHub Pages
if js.exists():
    j = js.read_text()
    j = j.replace(
        '"/_image".concat(t,"/w").concat(s,"/q").concat(i||75)',
        '"/CubixWebsite".concat(t)'
    )
    j = j.replace('"/_next/static/', '"/CubixWebsite/_next/static/')
    js.write_text(j)

# Add responsive design and night background
style = """
<style id="cubix-custom-fix">
html { scroll-behavior:smooth; }
body {
  background:#080d18 url("./cubix-night.jpg") center center / cover fixed no-repeat !important;
  color:#f5f7ff !important;
}
body::before {
  content:"";
  position:fixed;
  inset:0;
  background:linear-gradient(180deg,rgba(3,8,18,.48),rgba(3,8,18,.82));
  pointer-events:none;
  z-index:-1;
}
#__next, main { background:transparent !important; }
h1,h2,h3,h4,p,span { text-shadow:0 1px 3px rgba(0,0,0,.25); }
a { overflow-wrap:anywhere; }
img { max-width:100%; }
@media(max-width:700px) {
  body { background-attachment:scroll !important; }
  #__next { width:100% !important; overflow-x:hidden !important; }
  section,main { max-width:100% !important; }
  button,a { max-width:100%; }
}
</style>
"""
if 'id="cubix-custom-fix"' not in s:
    s = s.replace("</head>", style + "\n</head>")

# Remove empty screenshot/video sections and connect support email
script = """
<script id="cubix-content-fix">
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("h1,h2,h3,h4").forEach(function (heading) {
    if (/^screenshots?$/i.test(heading.textContent.trim())) {
      let box = heading;
      for (let i=0; i<3 && box.parentElement; i++) box=box.parentElement;
      box.style.display="none";
    }
  });

  document.querySelectorAll("video").forEach(v => {
    let box=v.parentElement;
    if(box) box.style.display="none";
  });

  document.querySelectorAll("a").forEach(function(a) {
    if (/discord/i.test(a.innerText)) {
      a.href="mailto:cubix.launcher.support@gmail.com?subject=Cubix%20Launcher%20Support";
      a.removeAttribute("target");
      a.innerText="Contact Support";
    }
  });
});
</script>
"""
if 'id="cubix-content-fix"' not in s:
    s = s.replace("</body>", script + "\n</body>")

html.write_text(s)

print("Cubix website fixes applied.")
print("Night background:", (root / "cubix-night.jpg").exists())
print("Logo:", (root / "cubix.png").exists())
print("HTML and image loader updated.")
