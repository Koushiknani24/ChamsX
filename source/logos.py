import json, os, sys
out=sys.argv[2]; os.makedirs(out,exist_ok=True)
g=json.load(open(sys.argv[1])); D=g["d"]; W=g["width"]; CAP=g["cap"]
BLUE="#0066FF"; HI="#258BFF"
# Forward X mark in a 100x100 box
A1="4,16 16,4 47,35 35,47"; A2="65,53 96,84 84,96 53,65"
B="4,84 16,96 80,32 68,20"; HEAD="52,8 92,8 92,48"
def mark(a=BLUE,b=HI,tf=""):
    return (f'<g{tf}><polygon fill="{a}" points="{A1}"/><polygon fill="{a}" points="{A2}"/>'
            f'<polygon fill="{b}" points="{B}"/><polygon fill="{b}" points="{HEAD}"/></g>')
GAP=70; S=CAP/100*1.0; PAD=40
TOT=W+GAP+CAP
def wordmark(text_fill,a,b,title):
    vb=f"{-PAD} {-PAD} {TOT+2*PAD} {CAP+2*PAD}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{title}"><title>{title}</title>'
            f'<path fill="{text_fill}" d="{D}"/>'+mark(a,b,f' transform="translate({W+GAP} 0) scale({S})"')+'</svg>')
files={
 "chamsx-logo-primary.svg":wordmark("#FFFFFF",BLUE,HI,"CHAMSX"),
 "chamsx-logo-white.svg":wordmark("#FFFFFF","#FFFFFF","#FFFFFF","CHAMSX"),
 "chamsx-logo-black.svg":wordmark("#080A10",BLUE,BLUE,"CHAMSX"),
 "chamsx-logo-black-mono.svg":wordmark("#080A10","#080A10","#080A10","CHAMSX"),
 "chamsx-symbol.svg":f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="CHAMSX Forward X"><title>CHAMSX Forward X</title>{mark()}</svg>',
 "chamsx-app-icon.svg":f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" role="img" aria-label="CHAMSX"><title>CHAMSX</title><defs><radialGradient id="g" cx="70%" cy="25%" r="80%"><stop offset="0" stop-color="#101C33"/><stop offset="1" stop-color="#080A10"/></radialGradient></defs><rect width="512" height="512" rx="112" fill="url(#g)"/><rect x="1.5" y="1.5" width="509" height="509" rx="110.5" fill="none" stroke="#273247" stroke-width="3"/>{mark(tf=" transform=\"translate(116 116) scale(2.8)\"")}</svg>',
 "favicon.svg":f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#080A10"/>{mark(tf=" transform=\"translate(10 10) scale(0.44)\"")}</svg>',
}
for n,c in files.items(): open(os.path.join(out,n),"w").write(c)
print(TOT, CAP)
