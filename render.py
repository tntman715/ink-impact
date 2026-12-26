"""Render a silent eight-beat title. Requires Pillow and ffmpeg."""
import math
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

ink, paper, signal = '#14120d', '#e4e0cc', '#ff5c26'
font = os.getenv('FONT', '/System/Library/Fonts/Supplemental/Arial Black.ttf')
title = sys.argv[1] if len(sys.argv)>1 else 'IMPACT'
face = ImageFont.truetype(font, 420)
label = ImageFont.truetype(font, 32)
bounds = face.getbbox(title)
mask = Image.new('L',(bounds[2]-bounds[0],bounds[3]-bounds[1]))
ImageDraw.Draw(mask).text((-bounds[0],-bounds[1]),title,255,font=face)

def frame(beat):
    im = Image.new('RGB',(1920,1080),paper)
    d = ImageDraw.Draw(im)
    pulse = math.exp(-6*(beat%1))
    for i in range(72):
        a = math.tau*i/72 + beat*math.tau/8/6
        def point(r, offset=0):
            return (960+r*math.cos(a+offset),540+r*math.sin(a+offset))
        d.polygon([point(290+45*(i%3)-60*pulse),point(1200,-.018),point(1200,.018)],ink)
    star=[]
    for i in range(32):
        a=i*math.pi/16
        r=(490 if i%2 else 310)*(1+.08*pulse)
        star.append((960+1.62*r*math.cos(a),540+r*math.sin(a)))
    d.polygon(star,signal,ink,10)
    s=1+.09*pulse
    glyph=mask.resize((int(1520*s),int(365*s)),Image.Resampling.LANCZOS)
    x,y=960-glyph.width//2,540-glyph.height//2
    for dx,dy in [(0,-9),(-9,0),(10,0),(0,12),(9,12)]:
        im.paste(paper,(x+dx,y+dy),glyph)
    im.paste(ink,(x,y),glyph)
    d.rectangle((755,801,1165,875),ink)
    d.text((960,838),'INK   /   112 BPM',paper,font=label,anchor='mm')
    return im

if __name__ == '__main__':
    frame(.4).save('assets/poster.png')
    with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
            '-s','1920x1080','-r','28','-i','-','-c:v','libx264','-crf','16',
            '-pix_fmt','yuv420p','-movflags','+faststart','assets/impact.mp4'],stdin=subprocess.PIPE) as proc:
        for n in range(120):
            proc.stdin.write(frame(n/15).tobytes())
    sys.exit(proc.returncode)
