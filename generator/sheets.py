from PIL import Image

# desktop: top hero shot + contact sheet
d = Image.open('/tmp/render/desk-full.png')
hero = d.crop((0, 0, 1440, 900)).resize((900, 562))
hero.save('/tmp/render/v-hero.png')

W, H = d.size
n = 8
sl = []
step = H // n + 1
for i in range(n):
    box = d.crop((0, i*step, W, min((i+1)*step, H)))
    scale = 420 / W
    sl.append(box.resize((420, int(box.height*scale))))
row_h = max(s.height for s in sl)
sheet = Image.new('RGB', (420*n + 8*(n-1), row_h), (30, 30, 30))
x = 0
for s in sl:
    sheet.paste(s, (x, 0)); x += 428
sheet.save('/tmp/render/v-desk-sheet.png')

# mobile contact sheet
m = Image.open('/tmp/render/mob-full.png')
n = 8
step = m.height // n + 1
sl = []
for i in range(n):
    box = m.crop((0, i*step, m.width, min((i+1)*step, m.height)))
    scale = 250 / m.width
    sl.append(box.resize((250, int(box.height*scale))))
row_h = max(s.height for s in sl)
sheet = Image.new('RGB', (250*n + 8*(n-1), row_h), (30, 30, 30))
x = 0
for s in sl:
    sheet.paste(s, (x, 0)); x += 258
sheet.save('/tmp/render/v-mob-sheet.png')
print('sheets done')
