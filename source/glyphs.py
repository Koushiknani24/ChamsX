import sys, json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
f=TTFont(sys.argv[1]); f=instantiateVariableFont(f,{"wght":700})
gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
os2=f['OS/2']; cap=os2.sCapHeight
x=0; parts=[]; track=20
for ch in "CHAMS":
    g=cmap[ord(ch)]; pen=SVGPathPen(gs)
    tp=TransformPen(pen,(1,0,0,-1,x,cap))
    gs[g].draw(tp); parts.append(pen.getCommands())
    x+=gs[g].width+track
print(json.dumps({"d":" ".join(parts),"width":x-track,"cap":cap,"upm":upm}))
