#!/usr/bin/env python3
"""Gera index.html: base (assets/bruto_base.mp4, fora do git) + legendas na abertura e no fim + zooms."""
DUR = 88.3
LEAD = 0.05
CAPS = [  # (inicio, fim, texto) em segundos do vídeo final
    (0.00, 0.90, "Se cometer"), (0.90, 2.10, "o latrocínio,"), (2.10, 2.72, "se cometer"),
    (2.72, 3.75, "o feminicídio,"), (3.75, 4.80, "se tirou a vida"), (4.80, 5.43, "de alguém,"),
    (5.43, 6.47, "se foi homicida,"), (6.47, 7.32, "se roubou,"), (7.32, 8.73, "se está envolvido"),
    (8.73, 9.65, "com o tráfico"), (9.65, 10.42, "de drogas,"), (10.42, 11.55, "tem que responder"),
    (11.55, 12.80, "no rigor da lei."),
    (85.20, 86.00, "Mas vamos também"), (86.00, 86.85, "penalizar nos"), (86.85, DUR, "rigores da lei."),
]
# (tempo, duracao, escala, ease, origem) — cortes secos = duracao 0
ZOOM = [
    (0.0, 3.70, 1.04, "none", "55% 30%"),
    (3.70, 0, 1.17, "none", "55% 28%"), (3.70, 3.6, 1.20, "none", "55% 28%"),
    (7.30, 0, 1.00, "none", "55% 30%"), (7.30, 3.1, 1.03, "none", "55% 30%"),
    # punch-in em "tem que responder no rigor da lei": o corte para o próximo
    # trecho (plano aberto, 1.0) vira uma mudança clara de enquadramento em vez de jump cut
    (10.40, 0, 1.22, "none", "52% 27%"), (10.40, 2.40, 1.25, "none", "52% 27%"),
    (12.80, 0, 1.00, "none", "50% 30%"),
    (86.00, 0, 1.12, "none", "50% 30%"), (86.00, DUR - 86.0, 1.15, "none", "50% 30%"),
]

caps_html = "\n".join(
    f'<div class="cap clip" data-start="{max(0, a - LEAD if i else a):.3f}" data-duration="{(b - (max(0, a - LEAD if i else a))):.3f}" data-track-index="2"><span>{t}</span></div>'
    for i, (a, b, t) in enumerate(CAPS))
zoom_js = "\n".join(
    (f'tl.set("#cam",{{scale:{s},transformOrigin:"{o}"}},{t});' if d == 0 else
     f'tl.to("#cam",{{scale:{s},transformOrigin:"{o}",duration:{d},ease:"{e}"}},{t});')
    for t, d, s, e, o in ZOOM)

html = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<style>
@font-face {{ font-family: CalSans; src: url(assets/fonts/CalSans.woff2) format("woff2"); }}
html,body {{ margin:0; width:1080px; height:1920px; background:#000; overflow:hidden; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; }}
#cam {{ position:absolute; inset:0; overflow:hidden; }}
#cam video {{ width:1080px; height:1920px; object-fit:cover; }}
.cap {{ position:absolute; left:0; top:1102px; width:1080px; height:140px; display:flex; align-items:center; justify-content:center; }}
.cap span {{ font-family:CalSans; font-size:82px; color:#fff; letter-spacing:-0.035em; white-space:nowrap;
  text-shadow:0 0 3px rgba(0,0,0,.45), 0 2px 10px rgba(0,0,0,.45); }}
</style></head>
<body><div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}">
<div id="cam">
<video id="base" class="clip" src="assets/bruto_base.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-track-index="0" playsinline></video>
</div>
{caps_html}
</div>
<script src="assets/gsap.min.js"></script>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{zoom_js}
tl.set({{}}, {{}}, {DUR});
window.__timelines["main"] = tl;
</script></body></html>
"""
open("index.html", "w").write(html)
print("ok", len(CAPS), "legendas")
