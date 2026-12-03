"""Gera index.html: vídeo bruto + legendas (estilo CalSans) + trechos do PL 329/2025.
Uso (dentro de motions/legenda_bruto01): python3 gerar.py
Edite assets/transcript.json para corrigir palavras e rode de novo."""
import html
import json

DUR = 61.81
words = json.load(open("assets/transcript.json"))

# ---- agrupa as palavras em legendas de até 3 palavras / 18 caracteres ----
FRACAS = {"o", "a", "os", "as", "de", "da", "do", "das", "dos", "na", "no", "em", "e", "que", "para", "um", "uma", "se", "ao", "nos", "por"}
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    text = " ".join(x["text"] for x in cur)
    nxt = words[i + 1] if i + 1 < len(words) else None
    gap = (nxt["start"] - w["end"]) if nxt else 9
    nxt_len = len(text) + 1 + len(nxt["text"]) if nxt else 99
    hard = w["text"][-1] in ".,!?;:" or gap > 0.35 or nxt is None
    if hard or len(cur) >= 3 or nxt_len > 18:
        carry = []
        # não termina a legenda numa palavra solta ("o", "de", "na"...): passa para a próxima
        while not hard and len(cur) > 1 and cur[-1]["text"].lower() in FRACAS:
            carry.insert(0, cur.pop())
        groups.append(cur)
        cur = carry
if cur:
    groups.append(cur)

caps = []
for i, g in enumerate(groups):
    start = g[0]["start"]
    end = groups[i + 1][0]["start"] if i + 1 < len(groups) else min(DUR, g[-1]["end"] + 0.6)
    end = min(end, g[-1]["end"] + 0.6)  # não segura a legenda em pausas longas
    caps.append((round(start, 2), round(max(end - start, 0.2), 2), " ".join(x["text"] for x in g)))

# ---- cartões do projeto de lei ----
# Escala: cabeçalho 455 pt -> 900 px (1,978 px/pt); Art. 1º 445 pt -> 1000 px (2,247 px/pt)
SA, SB = 1000 / 435, 1000 / 445


def box(x0, y0, x1, y1, s, pad=4):
    return f"left:{x0 * s - pad:.0f}px;top:{y0 * s - pad:.0f}px;width:{(x1 - x0) * s + 2 * pad:.0f}px;height:{(y1 - y0) * s + 2 * pad:.0f}px;"


# posições (pt) relativas ao recorte, tiradas do PDF
HL_AUTORIA = box(85 - 80, 261 - 68, 282 - 80, 272 - 68, SA)
HL_EMENTA = box(298 - 80, 296 - 68, 510 - 80, 348 - 68, SA)
HL_COTAS = box(155 - 75, 482 - 412, 380 - 75, 493 - 412, SB)

cap_html = "\n".join(
    f'        <div id="c{i}" class="clip cap" data-start="{s}" data-duration="{d}"><span>{html.escape(t)}</span></div>'
    for i, (s, d, t) in enumerate(caps)
)

page = f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cal Sans"; src: url("assets/fonts/CalSans.woff2") format("woff2"); font-weight: 400 700; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ width: 100%; height: 100%; position: relative; }}
      #bruto {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}

      /* Legendas: CalSans branca, sem contorno, poucas palavras */
      #caps {{ position: absolute; inset: 0; }}
      .cap {{ position: absolute; left: 60px; top: 1110px; width: 960px; height: 140px; display: flex; align-items: center; justify-content: center; }}
      .cap span {{
        display: block; color: #fff; font-family: "Cal Sans", sans-serif; font-size: 78px; line-height: 1.05;
        letter-spacing: -0.035em; text-align: center; white-space: nowrap;
        text-shadow: 0 2px 10px rgba(0,0,0,0.55), 0 0 24px rgba(0,0,0,0.35);
      }}

      /* Trechos do projeto de lei */
      .dim {{ position: absolute; inset: 0; }}
      .dim div {{ position: absolute; inset: 0; background: rgba(5,12,25,0.45); }}
      .doc {{ position: absolute; inset: 0; }}
      .paper {{ position: absolute; background: #fff; border-radius: 18px; overflow: hidden; box-shadow: 0 24px 60px rgba(0,0,0,0.45); }}
      #paperA {{ left: 40px; top: 230px; width: 1000px; height: 653px; }}
      .paperB {{ left: 40px; top: 430px; width: 1000px; height: 238px; }}
      .paper img {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; }}
      .hl {{ position: absolute; background: rgba(255,214,0,0.55); mix-blend-mode: multiply; border-radius: 4px; }}
      .chip {{
        position: absolute; left: 40px; top: 352px; height: 60px; padding: 0 24px; border-radius: 30px;
        background: #ffd600; color: #111; font-family: "Cal Sans", sans-serif; font-size: 34px; line-height: 60px; letter-spacing: -0.01em;
      }}
      .strike {{ position: absolute; height: 7px; background: #e11d2e; border-radius: 4px; }}
      #stamp {{
        position: absolute; left: 640px; top: 628px; padding: 10px 26px; border: 8px solid #e11d2e; border-radius: 14px;
        color: #e11d2e; font-family: "Cal Sans", sans-serif; font-size: 64px; letter-spacing: 0.04em; background: rgba(255,255,255,0.92);
      }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="bruto" class="clip" src="assets/bruto.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" playsinline></video>

      <!-- escurece o fundo enquanto o documento aparece -->
      <div id="dimA" class="clip dim" data-start="7.0" data-duration="7.7" data-track-index="1" data-track-kind="graphics"><div id="dimAi"></div></div>
      <div id="dimB" class="clip dim" data-start="16.9" data-duration="5.6" data-track-index="1" data-track-kind="graphics"><div id="dimBi"></div></div>
      <div id="dimC" class="clip dim" data-start="37.3" data-duration="4.4" data-track-index="1" data-track-kind="graphics"><div id="dimCi"></div></div>

      <!-- 1) cabeçalho: autoria e ementa -->
      <div id="docA" class="clip doc" data-start="7.0" data-duration="7.7" data-track-index="2" data-track-kind="graphics" data-layout-allow-overlap>
        <div id="paperA" class="paper">
          <img src="assets/pl-cabecalho.png" alt="PL 329/2025 - cabeçalho" />
          <div id="hlAutoria" class="hl" style="{HL_AUTORIA}"></div>
          <div id="hlEmenta" class="hl" style="{HL_EMENTA}"></div>
        </div>
      </div>

      <!-- 2) Art. 1º: a cota -->
      <div id="docB" class="clip doc" data-start="16.9" data-duration="5.6" data-track-index="2" data-track-kind="graphics" data-layout-allow-overlap>
        <div id="chipB" class="chip">PL nº 329/2025 · Art. 1º</div>
        <div id="paperB" class="paper paperB">
          <img src="assets/pl-art1.png" alt="PL 329/2025 - Art. 1º" />
          <div id="hlCotasB" class="hl" style="{HL_COTAS}"></div>
        </div>
      </div>

      <!-- 3) o trecho das cotas é retirado -->
      <div id="docC" class="clip doc" data-start="37.3" data-duration="4.4" data-track-index="2" data-track-kind="graphics" data-layout-allow-overlap>
        <div id="chipC" class="chip">PL nº 329/2025 · Art. 1º</div>
        <div id="paperC" class="paper paperB">
          <img src="assets/pl-art1-retirado.png" alt="PL 329/2025 - Art. 1º" />
          <div id="hlCotasC" class="hl" style="{HL_COTAS}"></div>
          <div id="strikeC" class="strike" style="{box(155 - 75, 487 - 412, 380 - 75, 487 - 412, SB, 0).replace('height:0px;', '')}"></div>
        </div>
        <div id="stamp">RETIRADO</div>
      </div>

      <div id="caps" data-track-kind="captions">
{cap_html}
      </div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});

      // legendas: entrada curta
      document.querySelectorAll(".cap").forEach((el) => {{
        const t = parseFloat(el.dataset.start);
        tl.fromTo(el.querySelector("span"), {{ scale: 0.88, y: 10 }}, {{ scale: 1, y: 0, duration: 0.14, ease: "back.out(2.5)" }}, t);
      }});

      const enter = (paper, dim, t) => {{
        tl.fromTo(dim, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, t);
        tl.fromTo(paper, {{ y: 120, rotation: -2, opacity: 0 }}, {{ y: 0, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(1.4)" }}, t);
      }};
      const leave = (els, dim, t) => {{
        tl.to(els, {{ y: -80, opacity: 0, duration: 0.3, ease: "power2.in" }}, t);
        tl.to(dim, {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, t);
      }};
      const mark = (el, t, d = 0.5) => tl.fromTo(el, {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: d, ease: "power2.out" }}, t);

      // 1) cabeçalho
      enter("#paperA", "#dimAi", 7.0);
      mark("#hlAutoria", 9.6);
      mark("#hlEmenta", 12.55, 0.6);
      leave(["#paperA"], "#dimAi", 14.35);

      // 2) Art. 1º
      enter(["#chipB", "#paperB"], "#dimBi", 16.9);
      mark("#hlCotasB", 18.4, 0.6);
      leave(["#chipB", "#paperB"], "#dimBi", 22.15);

      // 3) trecho retirado
      enter(["#chipC", "#paperC"], "#dimCi", 37.3);
      tl.set("#hlCotasC", {{ scaleX: 1 }}, 37.3);
      tl.fromTo("#strikeC", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: 0.45, ease: "power2.inOut" }}, 39.2);
      tl.fromTo("#stamp", {{ scale: 2.2, rotation: -14, opacity: 0 }}, {{ scale: 1, rotation: -10, opacity: 1, duration: 0.3, ease: "power3.in" }}, 40.3);
      leave(["#chipC", "#paperC", "#stamp"], "#dimCi", 41.35);

      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open("index.html", "w").write(page)
print(len(caps), "legendas")
for s, d, t in caps:
    print(s, d, t)
