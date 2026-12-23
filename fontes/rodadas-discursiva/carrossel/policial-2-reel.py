# Reel da Rodada 7 (Policial 2): slides sobre fundo verde-lousa, gancho nos primeiros 3,5 s
import pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parents[3]
SL = R/'posts/2026-12-28-rodadas-policial-2'; OUT = R/'posts/2026-12-29-reel-rodadas-policial-2'
T = pathlib.Path('/tmp/reel-policial-2'); T.mkdir(exist_ok=True)
F = R/'fontes/identidade/fonts'
fb = ImageFont.truetype(str(F/'Poppins-ExtraBold.ttf'), 58); fs = ImageFont.truetype(str(F/'Poppins-SemiBold.ttf'), 34)
VERDE = '#0F4A3C'
def quadro(n, gancho=None):
    im = Image.new('RGB', (1080, 1920), VERDE); im.paste(Image.open(SL/f'slide_0{n}.png').convert('RGB'), (0, 285))
    d = ImageDraw.Draw(im)
    if gancho:
        y = 70
        for l in gancho:
            w = d.textlength(l, font=fb); d.text(((1080-w)/2, y), l, font=fb, fill='white'); y += 80
    w = d.textlength('@auditor_discursivas', font=fs); d.text(((1080-w)/2, 1720), '@auditor_discursivas', font=fs, fill='#CFE5DC')
    p = T/f'q{n}{"g" if gancho else ""}.png'; im.save(p); return p
seq = [(quadro(1, ['Crime organizado na redação:', 'o que a banca quer ver?']), 3.5), (quadro(4), 7), (quadro(3), 6), (quadro(2), 5.5), (quadro(5), 6)]
clips = []
for i, (p, dur) in enumerate(seq):
    c = T/f'c{i}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', str(p), '-t', str(dur), '-r', '30', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '2', str(c)], check=True); clips.append(c)
(T/'lista.txt').write_text(''.join(f"file '{c}'\n" for c in clips))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(T/'lista.txt'), '-c', 'copy', '-movflags', '+faststart', str(OUT/'reel.mp4')], check=True)
Image.open(seq[0][0]).convert('RGB').save(OUT/'capa.jpg', quality=90)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1', '-i', str(OUT/'reel.mp4'), '-frames:v', '1', str(T/'quadro_1s.png')], check=True)
print('ok')
