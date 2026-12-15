#!/usr/bin/env python3
"""Movie Maker - local web app that turns a folder of photos into a Ken Burns movie.
Run:  python3 movie_maker.py [photo_folder]   (default: the folder containing "Movie Maker")
Then open http://127.0.0.1:8765
Needs: ffmpeg, and Python packages pillow numpy opencv-python-headless."""
import os, re, sys, json, math, time, random, bisect, shutil, tempfile, threading, subprocess, webbrowser
import multiprocessing as mp
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import unquote, urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
_args = [a for a in sys.argv[1:] if not a.startswith('--')]
FOLDER = os.path.abspath(_args[0]) if _args and __name__ == '__main__' else os.path.dirname(HERE)
PROJECT = os.path.join(HERE, 'project.json')
PORT = 8765
IMG_EXT = ('.jpg', '.jpeg', '.png', '.heic', '.webp', '.tif', '.tiff')
AUD_EXT = ('.m4a', '.mp3', '.aac', '.wav', '.aif', '.aiff', '.flac')
OW, OH, FPS = 1920, 1080, 30
S = 1.2; CW, CH = int(OW * S), int(OH * S)
XFADE, TITLE_STEP, END_STEP = 1.2, 5.5, 7.0
FONTS = ['/System/Library/Fonts/Supplemental/Georgia Italic.ttf', '/Library/Fonts/Georgia Italic.ttf',
         '/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrepagella-italic.otf',
         '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf']

def tool(name):
    for p in (os.environ.get('MM_' + name.upper()), shutil.which(name), f'/opt/homebrew/bin/{name}', f'/usr/local/bin/{name}'):
        if p and os.path.exists(p): return p
    return name

def natkey(s): return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]
def stem(f): return os.path.splitext(f)[0]

def list_photos(): return [f for f in os.listdir(FOLDER) if f.lower().endswith(IMG_EXT) and not f.startswith('.')]
def list_music(): return sorted([f for f in os.listdir(FOLDER) if f.lower().endswith(AUD_EXT) and not f.startswith('.')], key=natkey)

def default_order(files):
    first = [f for f in files if stem(f).lower() == 'first']; last = [f for f in files if stem(f).lower() == 'last']
    return first + sorted([f for f in files if f not in first + last], key=natkey) + last

def duration(path):
    try:  # ffprobe if present
        out = subprocess.run([tool('ffprobe'), '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                             capture_output=True, text=True).stdout.strip()
        return float(out)
    except Exception: pass
    try:  # otherwise ffmpeg alone: it prints "Duration: 00:06:59.33" for the input
        err = subprocess.run([tool('ffmpeg'), '-hide_banner', '-i', path], capture_output=True, text=True).stderr
        h, m, sec = re.search(r'Duration:\s*(\d+):(\d+):([\d.]+)', err).groups()
        return int(h) * 3600 + int(m) * 60 + float(sec)
    except Exception: return None

def load_project():
    p = {}
    if os.path.exists(PROJECT):
        try: p = json.load(open(PROJECT))
        except Exception: p = {}
    files = list_photos(); music = list_music()
    p.setdefault('title', ''); p.setdefault('ending', ''); p.setdefault('heart', True)
    p.setdefault('seconds', 5.0); p.setdefault('fit', 'song'); p.setdefault('output', os.path.basename(FOLDER) + '.mp4')
    if 'music' not in p: p['music'] = music[0] if music else ''
    if p['music'] and p['music'] not in music: p['music'] = ''
    if 'order' not in p: p['order'] = default_order(files)
    order = [f for f in p['order'] if f in files]
    new = sorted([f for f in files if f not in order], key=natkey)
    if new:  # new photos go before a final "Last" photo, otherwise at the end
        if order and stem(order[-1]).lower() == 'last': order = order[:-1] + new + order[-1:]
        else: order += new
    p['order'] = order
    p['excluded'] = [f for f in p.get('excluded', []) if f in files]
    return p

def save_project(p):
    keep = {k: p[k] for k in ('title', 'ending', 'heart', 'seconds', 'fit', 'output', 'music', 'order', 'excluded') if k in p}
    tmp = PROJECT + '.tmp'; json.dump(keep, open(tmp, 'w'), indent=1, ensure_ascii=False); os.replace(tmp, PROJECT)

# ---------------------------------------------------------------- rendering
def make_plan(p):
    items = []
    if p['title'].strip(): items.append(('title', p['title']))
    items += [('photo', f) for f in p['order'] if f not in p['excluded'] and os.path.exists(os.path.join(FOLDER, f))]
    if p['ending'].strip(): items.append(('end', p['ending']))
    nphoto = sum(1 for i in items if i[0] == 'photo')
    if not items: raise ValueError('Nothing to put in the movie.')
    fixed = sum(TITLE_STEP if k == 'title' else END_STEP if k == 'end' else 0 for k, *_ in items)
    music = os.path.join(FOLDER, p['music']) if p.get('music') else None
    song = duration(music) if music else None
    if music and not song: raise ValueError(f'Could not read the length of {p["music"]} (is ffmpeg installed?)')
    fit_song = bool(song) and p.get('fit', 'song') == 'song'
    if fit_song: T = song; pstep = (T - XFADE - fixed) / max(1, nphoto)
    else: pstep = max(1.5, float(p.get('seconds') or 5)); T = XFADE + fixed + pstep * nphoto
    if fit_song and nphoto and pstep < 1.5: raise ValueError(f'Too many photos for this song ({pstep:.1f} s each). Remove some or pick a longer song.')
    steps = [TITLE_STEP if k == 'title' else END_STEP if k == 'end' else pstep for k, *_ in items]
    start = [0.0]
    for s in steps[:-1]: start.append(start[-1] + s)
    L = [s + XFADE for s in steps]; L[-1] = T - start[-1]
    rnd = random.Random(90); motion = []
    for i, it in enumerate(items):
        m = (i % 2 == 1, rnd.uniform(-.7, .7), rnd.uniform(-.6, .15))
        motion.append((True, 0, 0) if it[0] != 'photo' else m)
    font = next((f for f in FONTS if os.path.exists(f)), None)
    return dict(folder=FOLDER, items=items, start=start, L=L, T=T, motion=motion, heart=bool(p.get('heart')),
                font=font, music=music, song=song, fit_song=fit_song, pstep=pstep, ffmpeg=tool('ffmpeg'))

_counter = None; _cache = {}
def _init(c):
    global _counter; _counter = c

def _bgcard():
    import numpy as np
    y, x = np.mgrid[0:CH, 0:CW].astype(np.float32)
    r = np.sqrt(((x - CW / 2) / (CW * .6)) ** 2 + ((y - CH / 2) / (CH * .6)) ** 2)
    v = np.clip(1 - r * .55, 0, 1)[..., None]
    return (np.array([46, 32, 26], np.float32) * v + 8).clip(0, 255).astype(np.uint8)

def _text_card(text, font, heart):
    import numpy as np, cv2
    from PIL import Image, ImageDraw, ImageFont
    lines = [l for l in text.strip().split('\n')]
    pil = Image.fromarray(_bgcard()); d = ImageDraw.Draw(pil)
    size = 150
    while True:
        f = ImageFont.truetype(font, size) if font else ImageFont.load_default()
        gap = int(size * 1.27); widest = max(d.textlength(l, font=f) for l in lines)
        total = gap * len(lines) + (int(size * 1.6) if heart else 0)
        if (widest <= CW * .8 and total <= CH * .7) or size <= 40: break
        size -= 6
    y = (CH - total) / 2
    for l in lines:
        w = d.textlength(l, font=f); d.text(((CW - w) / 2, y), l, font=f, fill=(246, 234, 214)); y += gap
    img = np.array(pil)
    if heart:
        sz = size * 1.0; cx, cy = CW / 2, y + size * .7; pts = []
        for k in range(360):
            t = math.radians(k)
            hx = 16 * math.sin(t) ** 3; hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            pts.append([(cx + hx * sz / 34) * 16, (cy - hy * sz / 34) * 16])
        cv2.fillPoly(img, [np.array(pts, np.int32)], (204, 41, 56), cv2.LINE_AA, shift=4)
    return img

def _photo_card(path):
    import numpy as np
    from PIL import Image, ImageOps, ImageFilter, ImageEnhance
    im = Image.open(path)
    try: im.draft('RGB', (CW, CH))
    except Exception: pass
    im = ImageOps.exif_transpose(im).convert('RGB')
    w, h = im.size; ar = w / h; sc = max(CW / w, CH / h)
    if ar >= 1.5:
        im = im.resize((math.ceil(w * sc), math.ceil(h * sc)), Image.LANCZOS)
        l = (im.width - CW) // 2; t = (im.height - CH) // 2; c = im.crop((l, t, l + CW, t + CH))
    else:
        bg = im.resize((max(1, int(w * sc / 8)), max(1, int(h * sc / 8))), Image.BILINEAR)
        bg = bg.filter(ImageFilter.GaussianBlur(6)).resize((math.ceil(w * sc), math.ceil(h * sc)), Image.BILINEAR)
        l = (bg.width - CW) // 2; t = (bg.height - CH) // 2; bg = bg.crop((l, t, l + CW, t + CH))
        bg = ImageEnhance.Brightness(bg).enhance(.45)
        fh = int(CH * .92); fw = int(fh * ar)
        if fw > CW * .92: fw = int(CW * .92); fh = int(fw / ar)
        bg.paste(im.resize((fw, fh), Image.LANCZOS), ((CW - fw) // 2, (CH - fh) // 2)); c = bg
    return np.array(c)

def _canvas(plan, i):
    if i in _cache: return _cache[i]
    kind, val = plan['items'][i]
    if kind == 'photo': c = _photo_card(os.path.join(plan['folder'], val))
    else: c = _text_card(val, plan['font'], plan['heart'] and kind == 'end')
    for k in list(_cache):
        if k < i - 1: del _cache[k]
    _cache[i] = c; return c

def _frame(plan, i, u):
    import numpy as np, cv2
    zin, px, py = plan['motion'][i]; s = u if zin else 1 - u
    zm = 1.15 if plan['items'][i][0] == 'photo' else 1.06
    z = 1 + (zm - 1) * s; vw, vh = CW / z, CH / z
    cx = CW / 2 + px * (CW - vw) / 2; cy = CH / 2 + py * (CH - vh) / 2; a = vw / OW
    M = np.float32([[1 / a, 0, -(cx - vw / 2) / a], [0, 1 / a, -(cy - vh / 2) / a]])
    return cv2.warpAffine(_canvas(plan, i), M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def _render_range(plan, a0, a1, out):
    import numpy as np, cv2
    _cache.clear()
    start, L, T, N = plan['start'], plan['L'], plan['T'], len(plan['items'])
    p = subprocess.Popen([plan['ffmpeg'], '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                          '-pix_fmt', 'yuv420p', '-threads', '1', out], stdin=subprocess.PIPE)
    black = np.zeros((OH, OW, 3), np.uint8)
    for f in range(a0, a1):
        t = f / FPS; j = bisect.bisect_right(start, t)
        act = [i for i in range(max(0, j - 2), min(N, j + 1)) if start[i] <= t < start[i] + L[i]]
        if not act: fr = black
        elif len(act) == 1: fr = _frame(plan, act[0], (t - start[act[0]]) / L[act[0]])
        else:
            i1, i2 = act[0], act[-1]; al = max(0, min(1, (t - start[i2]) / XFADE)); al = al * al * (3 - 2 * al)
            fr = cv2.addWeighted(_frame(plan, i1, (t - start[i1]) / L[i1]), 1 - al, _frame(plan, i2, (t - start[i2]) / L[i2]), al, 0)
        if t < 1.5: fr = cv2.addWeighted(fr, t / 1.5, black, 0, 0)
        if t > T - 2.5: fr = cv2.addWeighted(fr, max(0, (T - t) / 2.5), black, 0, 0)
        p.stdin.write(fr.tobytes())
        if _counter is not None and f % 5 == 0:
            with _counter.get_lock(): _counter.value += 5
    p.stdin.close(); p.wait()
    if p.returncode: raise RuntimeError('ffmpeg failed while encoding')

STATUS = {'state': 'idle', 'progress': 0, 'message': '', 'output': ''}
CANCEL = threading.Event()

def run_render(p):
    tmpdir = None
    try:
        STATUS.update(state='rendering', progress=0, message='Preparing…', output='')
        plan = make_plan(p); nf = int(round(plan['T'] * FPS))
        n = max(1, (os.cpu_count() or 2)); tmpdir = tempfile.mkdtemp(prefix='moviemaker-')
        bounds = [round(nf * k / n) for k in range(n + 1)]
        segs = [os.path.join(tmpdir, f'seg{k:02d}.mp4') for k in range(n)]
        ctx = mp.get_context('spawn'); counter = ctx.Value('i', 0)
        STATUS['message'] = f'Rendering {nf} frames on {n} cores…'
        with ctx.Pool(n, initializer=_init, initargs=(counter,)) as pool:
            res = pool.starmap_async(_render_range, [(plan, bounds[k], bounds[k + 1], segs[k]) for k in range(n)])
            while not res.ready():
                if CANCEL.is_set():
                    pool.terminate(); STATUS.update(state='idle', message='Cancelled.', progress=0); return
                STATUS['progress'] = min(.99, counter.value / nf); time.sleep(.5)
            res.get()
        STATUS.update(message='Adding music…', progress=.99)
        lst = os.path.join(tmpdir, 'list.txt')
        with open(lst, 'w') as fh:
            for s in segs: fh.write(f"file '{s}'\n")
        name = os.path.basename(p.get('output') or 'Movie.mp4')
        if not name.lower().endswith('.mp4'): name += '.mp4'
        final = os.path.join(FOLDER, name); tmp_out = os.path.join(tmpdir, 'out.mp4')
        cmd = [tool('ffmpeg'), '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst]
        if plan['music'] and plan['fit_song']:
            cmd += ['-i', plan['music'], '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '256k', '-shortest']
        elif plan['music']:  # photos set the length: repeat a short song, fade the music out at the end
            T = plan['T']; fade = min(4.0, T / 4)
            if plan['song'] < T: cmd += ['-stream_loop', '-1']
            cmd += ['-i', plan['music'], '-map', '0:v', '-map', '1:a', '-af', f'afade=t=out:st={T - fade:.3f}:d={fade:.3f}',
                    '-c:a', 'aac', '-b:a', '256k', '-t', f'{T:.3f}']
        cmd += ['-c:v', 'copy', '-movflags', '+faststart', tmp_out]
        subprocess.run(cmd, check=True)
        shutil.copyfile(tmp_out, final + '.part'); os.replace(final + '.part', final)
        STATUS.update(state='done', progress=1, output=name,
                      message=f'Done: {name} ({int(round(plan["T"])) // 60}:{int(round(plan["T"])) % 60:02d})')
    except Exception as e:
        STATUS.update(state='error', message=str(e))
    finally:
        CANCEL.clear()
        if tmpdir: shutil.rmtree(tmpdir, ignore_errors=True)

# ---------------------------------------------------------------- slide list
def mmss(t):
    t = int(round(t)); return f'{t // 60}:{t % 60:02d}'

def slide_rows(p):
    """One row per slide, timed exactly as the renderer will place it."""
    plan = make_plan(p); rows = []; n = 0
    for i, (kind, val) in enumerate(plan['items']):
        st = plan['start'][i]
        if i + 1 < len(plan['items']): on = plan['start'][i + 1] - st
        else: on = plan['T'] - st
        if kind == 'photo': n += 1; name, typ, f = stem(val), f'Photo {n}', val
        else:
            first = val.strip().split('\n')[0]
            name, typ, f = first + (' …' if '\n' in val.strip() else ''), 'Opening slide' if kind == 'title' else 'Closing slide', ''
        rows.append(dict(order=i + 1, name=name, type=typ, file=f, start=st, seconds=on))
    return plan, rows

def slides_csv(p):
    import csv, io
    plan, rows = slide_rows(p); buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(['Order', 'Slide', 'Type', 'Starts at (m:ss)', 'Starts at (seconds)', 'On screen (seconds)', 'File'])
    for r in rows: w.writerow([r['order'], r['name'], r['type'], mmss(r['start']), f"{r['start']:.1f}", f"{r['seconds']:.1f}", r['file']])
    return '\ufeff' + buf.getvalue()

def slides_html(p):
    from html import escape as E
    from urllib.parse import quote
    plan, rows = slide_rows(p)
    title = stem(os.path.basename(p.get('output') or 'Movie'))
    music = stem(p['music']) if p.get('music') else 'No music'
    trs = ''.join(
        f"<tr><td class=n>{r['order']}</td><td class=t>"
        + (f"<img src='/thumb/{quote(r['file'])}'>" if r['file'] else "<div class=card>Aa</div>")
        + f"</td><td><b>{E(r['name'])}</b><div class=ty>{E(r['type'])}</div></td>"
          f"<td class=tm>{mmss(r['start'])}</td><td class=tm>{r['seconds']:.1f} s</td></tr>" for r in rows)
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><title>{E(title)} – slide list</title><style>
body{{font:13px -apple-system,system-ui,sans-serif;color:#222;margin:28px}}
h1{{font:normal 24px Georgia,serif;margin:0}} .sub{{color:#666;margin:4px 0 16px}}
table{{border-collapse:collapse;width:100%}} th{{text-align:left;font-size:11px;color:#666;border-bottom:1.5px solid #444;padding:4px 6px}}
td{{border-bottom:1px solid #ddd;padding:4px 6px;vertical-align:middle}} tr{{page-break-inside:avoid}}
.n{{width:34px;color:#666}} .t{{width:64px}} .t img,.card{{width:56px;height:56px;object-fit:cover;display:block;border-radius:2px}}
.card{{background:#2e201a;color:#f6ead6;font:italic 18px Georgia,serif;display:flex;align-items:center;justify-content:center}}
.ty{{color:#888;font-size:11px}} .tm{{width:90px;font-variant-numeric:tabular-nums}}
.bar{{margin-bottom:14px}} .bar button,.bar a{{font:13px system-ui;padding:6px 12px;border:1px solid #ccc;border-radius:16px;background:#fff;color:#222;text-decoration:none;margin-right:6px;cursor:pointer}}
@media print{{.bar{{display:none}} body{{margin:0}}}}
</style></head><body>
<div class=bar><button onclick="print()">Print / Save as PDF</button><a href="/slides.csv">Download spreadsheet (CSV)</a></div>
<h1>{E(title)}</h1>
<div class=sub>{len(rows)} slides · length {mmss(plan['T'])} · music: {E(music)} · {time.strftime('%B %-d, %Y')}</div>
<table><thead><tr><th>#</th><th></th><th>Slide</th><th>Starts at</th><th>On screen</th></tr></thead><tbody>{trs}</tbody></table>
<script>window.addEventListener('load',()=>setTimeout(()=>print(),300));</script>
</body></html>"""

# ---------------------------------------------------------------- web server
def thumb_path(name):
    os.makedirs(os.path.join(FOLDER, 'thumbs'), exist_ok=True)
    t = os.path.join(FOLDER, 'thumbs', stem(name) + '.jpg')
    if not os.path.exists(t):
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(os.path.join(FOLDER, name))).convert('RGB')
        im.thumbnail((480, 480)); im.save(t, 'JPEG', quality=82)
    return t

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send(self, code, body, ctype='application/json'):
        if isinstance(body, (dict, list)): body = json.dumps(body, ensure_ascii=False).encode()
        elif isinstance(body, str): body = body.encode()
        self.send_response(code); self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body))); self.send_header('Cache-Control', 'no-store'); self.end_headers()
        self.wfile.write(body)
    def file(self, path, ctype):
        with open(path, 'rb') as fh: self.send(200, fh.read(), ctype)
    def safe(self, name):
        name = os.path.basename(unquote(name))
        if name not in list_photos(): raise FileNotFoundError
        return name
    def do_GET(self):
        u = urlparse(self.path).path
        try:
            if u == '/': return self.file(os.path.join(HERE, 'movie_maker.html'), 'text/html; charset=utf-8')
            if u == '/api/project':
                p = load_project(); music = list_music()
                return self.send(200, {'project': p, 'folder': os.path.basename(FOLDER), 'music_files': music,
                                       'durations': {m: duration(os.path.join(FOLDER, m)) for m in music}})
            if u == '/api/status': return self.send(200, STATUS)
            if u in ('/slides', '/slides.csv'):
                try: p = load_project(); body = slides_csv(p) if u.endswith('.csv') else slides_html(p)
                except ValueError as e: return self.send(200, f'<p style="font:15px system-ui;margin:30px">{e}</p>', 'text/html; charset=utf-8')
                if u.endswith('.csv'):
                    b = body.encode(); fn = stem(os.path.basename(p.get('output') or 'Movie')) + ' - slide list.csv'
                    self.send_response(200); self.send_header('Content-Type', 'text/csv; charset=utf-8')
                    self.send_header('Content-Disposition', "attachment; filename*=UTF-8''" + __import__('urllib.parse').parse.quote(fn))
                    self.send_header('Content-Length', str(len(b))); self.end_headers(); return self.wfile.write(b)
                return self.send(200, body, 'text/html; charset=utf-8')
            if u.startswith('/thumb/'): return self.file(thumb_path(self.safe(u[7:])), 'image/jpeg')
            if u.startswith('/photo/'):
                n = self.safe(u[7:]); return self.file(os.path.join(FOLDER, n), 'image/jpeg')
            self.send(404, {'error': 'not found'})
        except FileNotFoundError: self.send(404, {'error': 'not found'})
        except Exception as e: self.send(500, {'error': str(e)})
    def do_POST(self):
        u = urlparse(self.path).path
        data = json.loads(self.rfile.read(int(self.headers.get('Content-Length') or 0)) or b'{}')
        try:
            if u == '/api/project':
                p = load_project(); p.update({k: data[k] for k in data if k in p}); save_project(p); return self.send(200, {'ok': True})
            if u == '/api/render':
                if STATUS['state'] == 'rendering': return self.send(409, {'error': 'Already rendering'})
                p = load_project(); p.update({k: data[k] for k in data if k in p}); save_project(p)
                threading.Thread(target=run_render, args=(load_project(),), daemon=True).start(); return self.send(200, {'ok': True})
            if u == '/api/cancel': CANCEL.set(); return self.send(200, {'ok': True})
            if u == '/api/open':
                out = os.path.join(FOLDER, os.path.basename(STATUS.get('output') or load_project()['output']))
                if os.path.exists(out) and sys.platform == 'darwin':
                    subprocess.Popen(['open', '-R', out] if data.get('reveal') else ['open', out])
                return self.send(200, {'ok': os.path.exists(out)})
            self.send(404, {'error': 'not found'})
        except Exception as e: self.send(500, {'error': str(e)})

if __name__ == '__main__':
    mp.freeze_support()
    srv = ThreadingHTTPServer(('127.0.0.1', PORT), H)
    url = f'http://127.0.0.1:{PORT}/'
    print(f'Movie Maker for "{FOLDER}"\nOpen {url}  (press Ctrl-C here to stop)')
    if '--no-browser' not in sys.argv: threading.Timer(.8, lambda: webbrowser.open(url)).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
