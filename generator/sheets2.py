from PIL import Image

def sheet(src, out, n, w):
    im = Image.open(src)
    W, H = im.size
    step = H // n + 1
    sl = []
    for i in range(n):
        box = im.crop((0, i*step, W, min((i+1)*step, H)))
        sc = w / W
        sl.append(box.resize((w, int(box.height*sc))))
    row_h = max(s.height for s in sl)
    canvas = Image.new('RGB', (w*n + 8*(n-1), row_h), (40,40,40))
    x = 0
    for s in sl:
        canvas.paste(s, (x, 0)); x += w + 8
    canvas.save(out)

sheet('/tmp/render/idx-dark.png', '/tmp/render/v-idx.png', 9, 430)
sheet('/tmp/render/idx-en-light.png', '/tmp/render/v-en.png', 9, 430)
sheet('/tmp/render/idx-mob.png', '/tmp/render/v-mob.png', 8, 240)
sheet('/tmp/render/kb.png', '/tmp/render/v-kb.png', 5, 430)

# admin pages side by side (gate, dash, biz)
imgs = [Image.open(f'/tmp/render/{n}.png') for n in ['adm-gate','adm-dash','adm-biz']]
w = 480
sl = []
for im in imgs:
    sc = w / im.width
    sl.append(im.resize((w, int(im.height*sc))))
h = max(s.height for s in sl)
c = Image.new('RGB', (w*3+16, h), (40,40,40))
x = 0
for s in sl:
    c.paste(s, (x, 0)); x += w + 8
c.save('/tmp/render/v-admin.png')
print('sheets ok')
