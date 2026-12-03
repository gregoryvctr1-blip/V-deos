"""Gera index.html: vídeo bruto + legendas (estilo CalSans) + trechos do PL 329/2025.

Uso (dentro de motions/legenda_bruto01): python3 gerar.py
- Corrija palavras em assets/transcript.json e rode de novo.
- Precisa de assets/voz16k.wav (fora do git). Para recriar:
  ffmpeg -i ../../brutos/bruto-01.mov -vn -ac 1 -ar 16000 assets/voz16k.wav
"""
import html
import json
import math
import struct
import wave

DUR = 61.81
LEAD = 0.05  # legenda entra um tiquinho antes da voz (parece mais sincronizada)
words = json.load(open("assets/transcript.json"))

# ---- energia do áudio (10 ms) para achar o ataque real de cada legenda ----
w = wave.open("assets/voz16k.wav")
sr, n = w.getframerate(), w.getnframes()
pcm = struct.unpack("<%dh" % n, w.readframes(n))
hop = sr // 100
db = [20 * math.log10(1 + math.sqrt(sum(x * x for x in pcm[i:i + hop]) / hop)) for i in range(0, n - hop, hop)]


def snap_onset(t, floor):
    """Procura em [t-0,12 s, t+0,08 s] (nunca antes de `floor`) a maior subida de volume."""
    best, best_rise = t, 6.0  # exige subida de pelo menos 6 dB em 30 ms
    for f in range(max(3, int(max(t - 0.12, floor) * 100)), min(len(db) - 1, int((t + 0.08) * 100))):
        rise = db[f] - min(db[f - 3:f])
        if rise > best_rise:
            best, best_rise = f / 100, rise
    return best


# ---- agrupa em legendas curtas: até 2 palavras / 16 caracteres ----
FRACAS = {"o", "a", "os", "as", "de", "da", "do", "das", "dos", "na", "no", "em", "e", "que", "para",
          "um", "uma", "se", "ao", "nos", "por"}
groups, cur = [], []
for i, wd in enumerate(words):
    cur.append(wd)
    text = " ".join(x["text"] for x in cur)
    nxt = words[i + 1] if i + 1 < len(words) else None
    gap = (nxt["start"] - wd["end"]) if nxt else 9
    nxt_len = len(text) + 1 + len(nxt["text"]) if nxt else 99
    hard = wd["text"][-1] in ".,!?;:" or gap > 0.3 or nxt is None
    if hard or len(cur) >= 2 or nxt_len > 16:
        carry = []
        # não termina a legenda numa palavra solta ("o", "de", "na"...): passa para a próxima
        while not hard and len(cur) > 1 and cur[-1]["text"].lower() in FRACAS:
            carry.insert(0, cur.pop())
        groups.append(cur)
        cur = carry
if cur:
    groups.append(cur)

starts = []
for i, g in enumerate(groups):
    floor = groups[i - 1][-1]["end"] - 0.03 if i else 0.0  # não invade a palavra anterior
    starts.append(max(0.0, snap_onset(g[0]["start"], floor) - LEAD))
caps = []
for i, g in enumerate(groups):
    s = starts[i]
    end = g[-1]["end"] + 0.12  # some quando a última palavra termina
    if i + 1 < len(groups):
        nxt_s = starts[i + 1]
        end = nxt_s if nxt_s - end < 0.25 else min(end, nxt_s)  # sem piscar em buracos curtos
    end = min(end, DUR)
    caps.append((round(s, 2), round(max(end - s, 0.15), 2), " ".join(x["text"] for x in g)))

# ---- trechos do projeto (abaixo do rosto) ----
DOCS = [(7.0, 14.7), (16.9, 22.5), (37.3, 41.7)]


def in_doc(t):
    return any(a - 0.05 <= t < b for a, b in DOCS)


SA = 940 / 435  # cabeçalho: 435 pt -> 940 px
SB = 940 / 445  # Art. 1º: 445 pt -> 940 px


def box(x0, y0, x1, y1, s, pad=4):
    return (f"left:{x0 * s - pad:.0f}px;top:{y0 * s - pad:.0f}px;"
            f"width:{(x1 - x0) * s + 2 * pad:.0f}px;height:{(y1 - y0) * s + 2 * pad:.0f}px;")


# posições (pt) relativas a cada recorte, tiradas do PDF
HL_AUTORIA = box(85 - 80, 261 - 212, 282 - 80, 272 - 212, SA)
HL_EMENTA = box(298 - 80, 296 - 212, 510 - 80, 348 - 212, SA)
HL_COTAS = box(155 - 75, 482 - 412, 380 - 75, 493 - 412, SB)
STRIKE = (f"left:{(155 - 75) * SB:.0f}px;top:{(487.5 - 412) * SB - 3:.0f}px;"
          f"width:{(380 - 155) * SB:.0f}px;")

# enquanto o documento está na tela, não há legenda
visiveis = []
for s, d, t in caps:
    if in_doc(s + LEAD):
        fim_doc = next(b for a, b in DOCS if a - 0.05 <= s + LEAD < b)
        if s + d - fim_doc < 0.25:
            continue
        d, s = round(s + d - fim_doc, 2), fim_doc  # frase continua depois do documento: entra quando ele sai
    for a, b in DOCS:
        if s < a < s + d:
            d = round(a - s, 2)  # corta a legenda quando o documento entra
    if d >= 0.15:
        visiveis.append((s, d, t))
caps = visiveis

cap_html = "\n".join(
    f'        <div id="c{i}" class="clip cap" data-start="{s}" '
    f'data-duration="{d}"><span>{html.escape(t)}</span></div>'
    for i, (s, d, t) in enumerate(caps)
)

page = f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cal Sans"; src: url("assets/fonts/CalSans.woff2") format("woff2"); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ width: 100%; height: 100%; position: relative; }}
      #cam {{ position: absolute; inset: 0; overflow: hidden; }}
      #bruto {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}

      /* Legendas: CalSans branca, sem contorno, poucas palavras, sem animação */
      #caps {{ position: absolute; inset: 0; }}
      .cap {{ position: absolute; left: 60px; top: 1110px; width: 960px; height: 140px; display: flex; align-items: center; justify-content: center; }}
      .cap span {{
        display: block; color: #fff; font-family: "Cal Sans", sans-serif; font-size: 78px; line-height: 1.05;
        letter-spacing: -0.035em; text-align: center; white-space: nowrap;
        text-shadow: 0 0 3px rgba(0,0,0,0.55), 0 2px 10px rgba(0,0,0,0.6), 0 0 28px rgba(0,0,0,0.4);
      }}

      /* Trechos do projeto de lei: abaixo do rosto, sem cobrir a cabeça */
      .doc {{ position: absolute; inset: 0; }}
      .paper {{ position: absolute; left: 70px; top: 1080px; width: 940px; background: #fff; border-radius: 16px; overflow: hidden; box-shadow: 0 18px 44px rgba(0,0,0,0.45); }}
      #paperA {{ height: 303px; }}
      .paperB {{ height: 279px; }}
      .paper img {{ position: absolute; left: 0; width: 940px; }}
      #paperA img {{ top: 0; height: 303px; }}
      .paperB img {{ top: 56px; height: 223px; }}
      .band {{
        position: absolute; left: 0; top: 0; width: 940px; height: 56px; background: #ffd600; color: #111;
        font-family: "Cal Sans", sans-serif; font-size: 32px; line-height: 56px; padding-left: 24px; letter-spacing: -0.01em;
      }}
      .marks {{ position: absolute; left: 0; width: 940px; }}
      #marksA {{ top: 0; height: 303px; }}
      .paperB .marks {{ top: 56px; height: 223px; }}
      .hl {{ position: absolute; background: rgba(255,214,0,0.55); mix-blend-mode: multiply; border-radius: 4px; }}
      .strike {{ position: absolute; height: 6px; background: #e11d2e; border-radius: 3px; }}
      #stamp {{
        position: absolute; left: 690px; top: 1033px; padding: 4px 22px; border: 7px solid #e11d2e; border-radius: 12px;
        color: #e11d2e; font-family: "Cal Sans", sans-serif; font-size: 54px; letter-spacing: 0.04em; background: rgba(255,255,255,0.94);
      }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="cam">
        <video id="bruto" class="clip" src="assets/bruto.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" playsinline></video>
      </div>


      <!-- 1) cabeçalho: autoria e ementa -->
      <div id="docA" class="clip doc" data-start="{DOCS[0][0]}" data-duration="{DOCS[0][1] - DOCS[0][0]:.1f}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap>
        <div id="paperA" class="paper">
          <img src="assets/pl-cabecalho.png" alt="PL 329/2025 - cabeçalho" />
          <div id="marksA" class="marks">
            <div id="hlAutoria" class="hl" style="{HL_AUTORIA}"></div>
            <div id="hlEmenta" class="hl" style="{HL_EMENTA}"></div>
          </div>
        </div>
      </div>

      <!-- 2) Art. 1º: a cota -->
      <div id="docB" class="clip doc" data-start="{DOCS[1][0]}" data-duration="{DOCS[1][1] - DOCS[1][0]:.1f}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap>
        <div id="paperB" class="paper paperB">
          <div class="band">PL nº 329/2025 · Art. 1º</div>
          <img src="assets/pl-art1.png" alt="PL 329/2025 - Art. 1º" />
          <div class="marks"><div id="hlCotasB" class="hl" style="{HL_COTAS}"></div></div>
        </div>
      </div>

      <!-- 3) o trecho das cotas é retirado -->
      <div id="docC" class="clip doc" data-start="{DOCS[2][0]}" data-duration="{DOCS[2][1] - DOCS[2][0]:.1f}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap>
        <div id="paperC" class="paper paperB">
          <div class="band">PL nº 329/2025 · Art. 1º</div>
          <img src="assets/pl-art1-retirado.png" alt="PL 329/2025 - Art. 1º" />
          <div class="marks">
            <div id="hlCotasC" class="hl" style="{HL_COTAS}"></div>
            <div id="strikeC" class="strike" style="{STRIKE}"></div>
          </div>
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

      const enter = (el, t) => tl.fromTo(el, {{ opacity: 0, scale: 0.96 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "power2.out" }}, t);
      const leave = (els, t) => tl.to(els, {{ opacity: 0, scale: 0.98, duration: 0.35, ease: "power2.in" }}, t);

      // zoom leve da câmera (centrado no rosto): aproximações lentas e "socos" curtos na ênfase
      tl.set("#cam", {{ scale: 1, transformOrigin: "50% 32%" }}, 0);
      const Z = [
        // [início, duração, escala final, ease]
        [0.0, 3.2, 1.06, "sine.inOut"],      // abertura: aproxima devagar
        [3.25, 0.35, 1.10, "power2.out"],    // "É isso mesmo": soco
        [5.2, 1.6, 1.00, "sine.inOut"],      // "Hoje na Câmara": afasta
        [6.8, 16.0, 1.05, "none"],           // projeto: deriva lenta
        [23.1, 0.9, 1.00, "sine.inOut"],     // "Nós nos posicionamos": afasta
        [24.0, 9.9, 1.05, "none"],           // argumento: aproxima devagar
        [34.0, 0.35, 1.09, "power2.out"],    // "não há lei federal": soco
        [36.9, 1.2, 1.02, "sine.inOut"],     // volta
        [38.1, 6.6, 1.06, "none"],
        [44.85, 0.9, 1.00, "sine.inOut"],    // "Já quero ressaltar": afasta
        [45.8, 4.6, 1.05, "none"],
        [50.4, 0.35, 1.09, "power2.out"],    // "porém": soco
        [51.0, 5.7, 1.01, "sine.inOut"],     // afasta devagar
        [56.7, {DUR} - 56.7, 1.07, "sine.in"], // fecho: aproxima até o fim
      ];
      Z.forEach(([t, d, s, e]) => tl.to("#cam", {{ scale: s, duration: d, ease: e }}, t));
      const mark = (el, t, d = 0.5) => tl.fromTo(el, {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: d, ease: "power2.out" }}, t);

      // 1) cabeçalho
      enter("#paperA", {DOCS[0][0]});
      mark("#hlAutoria", 9.6);
      mark("#hlEmenta", 12.55, 0.6);
      leave("#paperA", {DOCS[0][1] - 0.3:.2f});

      // 2) Art. 1º
      enter("#paperB", {DOCS[1][0]});
      mark("#hlCotasB", 18.35, 0.6);
      leave("#paperB", {DOCS[1][1] - 0.3:.2f});

      // 3) trecho retirado
      enter("#paperC", {DOCS[2][0]});
      tl.set("#hlCotasC", {{ scaleX: 1 }}, {DOCS[2][0]});
      tl.fromTo("#strikeC", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: 0.45, ease: "power2.inOut" }}, 39.15);
      tl.fromTo("#stamp", {{ scale: 2, rotation: -14, opacity: 0 }}, {{ scale: 1, rotation: -8, opacity: 1, duration: 0.28, ease: "power3.in" }}, 40.1);
      leave(["#paperC", "#stamp"], {DOCS[2][1] - 0.3:.2f});

      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open("index.html", "w").write(page)
print(len(caps), "legendas")
for s, d, t in caps:
    print(f"{s:6.2f} +{d:.2f}  {t}")
