#!/usr/bin/env python3
"""Builds the picture showcase of Crawl of Fame for the owner (one HTML page plus its pictures).

Usage: python3 build_page.py <manifest.json> <outdir> [ct_base]
  manifest: {"title", "lede", "meta": {...}, "sections": [{"id", "title", "intro", "items": [
             {"src": "{ct}/tour_w4/w4_entry.png", "caption": "...", "source": "tour_w4 · w4_entry"}]}]}
  {ct} in a src is replaced by ct_base (the folder that holds one output folder per crawltest script).
Writes <outdir>/index.html and <outdir>/img/*.jpg and prints the files map for the Artifact publish.
Pictures that are missing are left out and listed on stderr (never silently).
"""
import html
import json
import os
import sys

from PIL import Image

MAX_W = 1600      # wide enough for the GUI text of a 1920x1080 shot, small enough for a phone
QUALITY = 82


def esc(s):
    return html.escape(s or "", quote=True)


def main():
    manifest, out = sys.argv[1], sys.argv[2]
    ct = sys.argv[3] if len(sys.argv) > 3 else ""
    m = json.load(open(manifest, encoding="utf-8"))
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    files, missing, sections = {}, [], []
    for si, sec in enumerate(m["sections"]):
        figs = []
        for ii, it in enumerate(sec["items"]):
            src = it["src"].replace("{ct}", ct)
            if not os.path.isfile(src):
                missing.append(src)
                continue
            name = f"img/{si + 1:02d}-{sec['id']}-{ii + 1:02d}.jpg"
            im = Image.open(src).convert("RGB")
            if im.width > MAX_W:
                im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
            im.save(os.path.join(out, name), "JPEG", quality=QUALITY, optimize=True, progressive=True)
            files[name] = os.path.join(out, name)
            figs.append((name, im.width, im.height, it))
        if figs:
            sections.append((sec, figs))
    for s in missing:
        print("missing:", s, file=sys.stderr)

    nav = "".join(f'<a href="#{esc(s["id"])}">{esc(s["title"])}</a>' for s, _ in sections)
    body = []
    n = 0
    for k, (sec, figs) in enumerate(sections):
        cards = []
        for name, w, h, it in figs:
            cards.append(
                f'<figure><button class="shot" data-i="{n}" aria-label="Bild vergrößern: {esc(it["caption"])}">'
                f'<img src="{name}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(it["caption"])}">'
                f'</button><figcaption><span class="cap">{esc(it["caption"])}</span>'
                f'<span class="src">{esc(it.get("source", ""))}</span></figcaption></figure>')
            n += 1
        body.append(
            f'<section id="{esc(sec["id"])}"><header class="sh"><span class="num">{k + 1:02d}</span>'
            f'<div><h2>{esc(sec["title"])}</h2><p>{esc(sec.get("intro", ""))}</p></div></header>'
            f'<div class="grid">{"".join(cards)}</div></section>')
    meta = m.get("meta", {})
    facts = "".join(f"<li><b>{esc(k)}</b> {esc(v)}</li>" for k, v in meta.items())
    page = TEMPLATE.replace("%TITLE%", esc(m["title"])).replace("%LEDE%", esc(m.get("lede", ""))) \
        .replace("%FACTS%", facts).replace("%NAV%", nav).replace("%BODY%", "".join(body)) \
        .replace("%COUNT%", str(n)).replace("%FOOT%", esc(m.get("foot", "")))
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    total = sum(os.path.getsize(p) for p in files.values())
    print(f"{n} pictures in {len(sections)} sections, {total / 1e6:.1f} MB", file=sys.stderr)
    print(json.dumps(files))


TEMPLATE = r"""<title>%TITLE%</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap">
<style>
:root{
  --bg:#121015; --panel:#1b1720; --panel2:#231e29; --ink:#f3ead8; --muted:#b8ac97; --dim:#8a8070;
  --gold:#f2c14e; --gold2:#ffdf8a; --red:#c8343c; --line:#2f2934; --shadow:rgba(0,0,0,.45);
  color-scheme:dark;
}
*{box-sizing:border-box}
[hidden]{display:none!important}
html{scroll-behavior:smooth;scroll-padding-top:64px}
body{margin:0;background:var(--bg);color:var(--ink);font:400 15px/1.55 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  -webkit-text-size-adjust:100%}
.wrap{max-width:1240px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));
  padding-right:max(16px,env(safe-area-inset-right,0px))}
/* the marquee: a row of bulbs above the title, the way a show's sign is lit */
.marquee{height:10px;margin-bottom:22px;background:radial-gradient(circle at 5px 5px,var(--gold2) 0 2.6px,transparent 3.2px) 0 0/18px 10px repeat-x;
  filter:drop-shadow(0 0 4px rgba(242,193,78,.55));opacity:.9}
.hero{padding-block:40px 18px;border-bottom:1px solid var(--line)}
.kicker{display:inline-flex;align-items:center;gap:8px;font:500 12px/1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.12em;
  text-transform:uppercase;color:var(--gold)}
.kicker i{width:9px;height:9px;border-radius:50%;background:var(--red);box-shadow:0 0 0 3px rgba(200,52,60,.25),0 0 10px var(--red)}
h1{font:400 clamp(44px,9vw,92px)/.92 "Bebas Neue",Impact,"Arial Narrow",sans-serif;letter-spacing:.01em;margin:14px 0 12px;
  text-wrap:balance;color:var(--ink)}
h1 span{color:var(--gold)}
.lede{max-width:62ch;color:var(--muted);font-size:16px;margin:0 0 16px}
.facts{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:8px 18px;font:400 12.5px/1.4 "JetBrains Mono",ui-monospace,monospace;color:var(--dim)}
.facts b{color:var(--muted);font-weight:400;margin-right:4px}
nav{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:rgba(18,16,21,.92);backdrop-filter:blur(8px);
  -webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
nav .wrap{display:flex;gap:6px;overflow-x:auto;padding-block:10px;scrollbar-width:none}
nav .wrap::-webkit-scrollbar{display:none}
nav a{flex:0 0 auto;color:var(--muted);text-decoration:none;font:500 13px/1 Inter,system-ui,sans-serif;padding:8px 12px;border:1px solid var(--line);
  border-radius:999px;background:var(--panel)}
nav a:hover,nav a:focus-visible{color:var(--bg);background:var(--gold);border-color:var(--gold);outline:none}
section{padding-block:34px 8px}
.sh{display:flex;gap:14px;align-items:flex-start;margin-bottom:16px}
.num{font:400 30px/1 "Bebas Neue",Impact,sans-serif;color:var(--bg);background:var(--gold);border-radius:6px;padding:7px 8px 4px;min-width:44px;
  text-align:center;flex:0 0 auto}
h2{font:400 clamp(28px,5vw,40px)/1 "Bebas Neue",Impact,"Arial Narrow",sans-serif;letter-spacing:.02em;margin:2px 0 6px;text-wrap:balance}
.sh p{margin:0;color:var(--muted);max-width:66ch}
.sh div{min-width:0}
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr))}
figure{margin:0;background:var(--panel);border:1px solid var(--line);border-radius:10px;overflow:hidden;min-width:0;
  box-shadow:0 8px 24px var(--shadow)}
.shot{display:block;width:100%;padding:0;border:0;background:#000;cursor:zoom-in}
.shot img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;max-width:100%}
.shot:focus-visible{outline:3px solid var(--gold);outline-offset:-3px}
figcaption{padding:10px 12px 12px;display:flex;flex-direction:column;gap:4px}
.cap{font-size:14.5px;line-height:1.45}
.src{font:400 11.5px/1.3 "JetBrains Mono",ui-monospace,monospace;color:var(--dim);overflow-wrap:anywhere}
footer{margin-top:40px;padding-block:22px 40px;border-top:1px solid var(--line);color:var(--dim);font-size:13px}
footer p{max-width:70ch;margin:0}
/* the viewer */
.lb{position:fixed;inset:0;z-index:20;background:#0a090c;display:flex;flex-direction:column;
  padding:calc(env(safe-area-inset-top,0px) + 8px) max(8px,env(safe-area-inset-right,0px)) calc(env(safe-area-inset-bottom,0px) + 10px) max(8px,env(safe-area-inset-left,0px))}
.lb .bar{display:flex;justify-content:space-between;align-items:center;gap:8px;color:var(--dim);font:400 12px/1 "JetBrains Mono",monospace;padding:4px 4px 8px}
.lb .stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;touch-action:pan-y}
.lb img{max-width:100%;max-height:100%;object-fit:contain;border-radius:4px}
.lb .txt{padding:10px 6px 0;max-width:900px;margin:0 auto;width:100%}
.lb .txt .cap{font-size:15px}
.lb button.ctl{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:999px;font:500 14px/1 Inter,sans-serif;
  padding:10px 14px;cursor:pointer;min-width:44px;min-height:40px}
.lb button.ctl:hover,.lb button.ctl:focus-visible{background:var(--gold);color:var(--bg);outline:none}
.lb .nav2{display:flex;gap:8px}
@media (max-width:520px){ body{font-size:14.5px} .hero{padding-block:28px 14px} .sh{gap:10px} .num{min-width:38px;font-size:26px} }
@media (prefers-reduced-motion:reduce){ html{scroll-behavior:auto} }
</style>

<div class="wrap hero">
  <div class="marquee" aria-hidden="true"></div>
  <span class="kicker"><i></i>On air · Zwischenstand</span>
  <h1>Crawl <span>of</span> Fame</h1>
  <p class="lede">%LEDE%</p>
  <ul class="facts">%FACTS%</ul>
</div>
<nav aria-label="Bereiche"><div class="wrap">%NAV%</div></nav>
<main class="wrap">%BODY%</main>
<footer class="wrap"><p>%FOOT%</p></footer>

<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="Bildansicht">
  <div class="bar"><span id="lbn"></span><div class="nav2">
    <button class="ctl" id="lbp" aria-label="Vorheriges Bild">‹</button>
    <button class="ctl" id="lbx" aria-label="Schließen">Schließen</button>
    <button class="ctl" id="lbf" aria-label="Nächstes Bild">›</button></div></div>
  <div class="stage" id="lbs"><img id="lbi" alt=""></div>
  <div class="txt"><div class="cap" id="lbc"></div><div class="src" id="lbr"></div></div>
</div>
<script>
(function(){
  var shots=[].slice.call(document.querySelectorAll('.shot')), lb=document.getElementById('lb'),
      img=document.getElementById('lbi'), cap=document.getElementById('lbc'), src=document.getElementById('lbr'),
      num=document.getElementById('lbn'), cur=0, last=null, total=%COUNT%;
  function show(i){
    cur=(i+shots.length)%shots.length; var b=shots[cur], f=b.closest('figure');
    img.src=b.querySelector('img').getAttribute('src'); img.alt=b.querySelector('img').alt;
    cap.textContent=f.querySelector('.cap').textContent; src.textContent=f.querySelector('.src').textContent;
    num.textContent=(cur+1)+' / '+total;
  }
  function open(i){ last=document.activeElement; show(i); lb.hidden=false; document.body.style.overflow='hidden';
    document.getElementById('lbx').focus(); }
  function close(){ lb.hidden=true; document.body.style.overflow=''; if(last) last.focus(); }
  shots.forEach(function(b){ b.addEventListener('click',function(){ open(+b.dataset.i); }); });
  document.getElementById('lbx').onclick=close;
  document.getElementById('lbp').onclick=function(){ show(cur-1); };
  document.getElementById('lbf').onclick=function(){ show(cur+1); };
  document.getElementById('lbs').addEventListener('click',function(e){ if(e.target!==img) close(); });
  document.addEventListener('keydown',function(e){ if(lb.hidden) return;
    if(e.key==='Escape') close(); else if(e.key==='ArrowLeft') show(cur-1); else if(e.key==='ArrowRight') show(cur+1); });
  var x0=null; lb.addEventListener('touchstart',function(e){ x0=e.touches[0].clientX; },{passive:true});
  lb.addEventListener('touchend',function(e){ if(x0===null) return; var dx=e.changedTouches[0].clientX-x0; x0=null;
    if(Math.abs(dx)>50) show(cur+(dx<0?1:-1)); },{passive:true});
})();
</script>
"""

if __name__ == "__main__":
    main()
