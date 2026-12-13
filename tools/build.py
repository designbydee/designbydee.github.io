import os, shutil, sys
SC=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=os.path.expanduser("~/Downloads")
P=os.path.expanduser("~/deepti-portfolio")   # Deepti moved the site folder here (2026-12-10)
pre='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>'
s=open(f"{SC}/portfolio.html").read()
def assets():
    if os.path.isdir(f"{SC}/assets"): shutil.copytree(f"{SC}/assets", f"{P}/assets", dirs_exist_ok=True)
out=pre+s+'</html>'
if "--preview" in sys.argv:
    open(f"{SC}/preview.html","w").write(out); open(f"{P}/preview.html","w").write(out); assets()
    print("preview", len(out)); sys.exit()
open(f"{SC}/deepti-portfolio.html","w").write(out)
open(f"{P}/deepti-portfolio.html","w").write(out)
open(f"{D}/deepti-portfolio.html","w").write(out.replace('"assets/','"../deepti-portfolio/assets/').replace("'assets/","'../deepti-portfolio/assets/"))
assets()
print("built", len(out))
