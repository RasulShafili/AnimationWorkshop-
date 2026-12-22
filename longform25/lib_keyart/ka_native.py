"""Pixel kernels of lib_keyart. The C source below is compiled once with gcc into cache/ (about 1 s); without gcc the
numpy/scipy fallback at the end draws the same picture 10-20 times slower.

Frame buffer = float32 [H, W, 4], channels R G B x, range 0..255 (may exceed it: grade() rolls it off).
Sprites and plates = uint8 premultiplied RGBA. Every function works in place on the frame unless it says otherwise.
The source lives in this .py file so that filmkit's source hash sees a kernel change."""
import ctypes
import hashlib
import os
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CACHE = Path(os.environ.get("KEYART_CACHE", HERE / "cache"))

SRC = r"""
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef float v4 __attribute__((vector_size(16)));
static inline v4 px(const uint8_t *p){ v4 r={p[0],p[1],p[2],p[3]}; return r; }
static inline int ci(int v,int hi){ return v<0?0:(v>hi?hi:v); }
static inline void cw(float t,float *w){            /* Catmull-Rom */
  float t2=t*t,t3=t2*t; w[0]=-.5f*t+t2-.5f*t3; w[1]=1.f-2.5f*t2+1.5f*t3; w[2]=.5f*t+2.f*t2-1.5f*t3; w[3]=-.5f*t2+.5f*t3; }
/* opaque=1: clamp at the border; 0: outside the picture is transparent */
static inline v4 samp(const uint8_t *s,int w,int h,float x,float y,int opaque){
  int ix=(int)floorf(x), iy=(int)floorf(y); float wx[4],wy[4]; cw(x-ix,wx); cw(y-iy,wy);
  v4 r={0,0,0,0};
  if(ix>=1&&iy>=1&&ix<w-2&&iy<h-2){
    const uint8_t *p=s+4*((size_t)(iy-1)*w+ix-1);
    for(int j=0;j<4;j++,p+=4*(size_t)w) r+=(px(p)*wx[0]+px(p+4)*wx[1]+px(p+8)*wx[2]+px(p+12)*wx[3])*wy[j];
  } else if(opaque){
    for(int j=0;j<4;j++){ const uint8_t *p=s+4*(size_t)ci(iy-1+j,h-1)*w; v4 q={0,0,0,0};
      for(int i=0;i<4;i++) q+=px(p+4*ci(ix-1+i,w-1))*wx[i]; r+=q*wy[j]; }
  } else {
    if(ix<-2||iy<-2||ix>w||iy>h) return r;
    for(int j=0;j<4;j++){ int yy=iy-1+j; if(yy<0||yy>=h) continue; const uint8_t *p=s+4*(size_t)yy*w; v4 q={0,0,0,0};
      for(int i=0;i<4;i++){ int xx=ix-1+i; if(xx>=0&&xx<w) q+=px(p+4*xx)*wx[i]; } r+=q*wy[j]; }
  }
  float a=r[3]<0?0:(r[3]>255?255:r[3]); r[3]=a;
  for(int k=0;k<3;k++) r[k]=r[k]<0?0:(r[k]>a?a:r[k]);
  return r; }
/* m: output pixel -> pixel of level A. level B = the next smaller one, scale rb, blended by mix.
   grid[gh][gw][3] over level A: dx, dy (level A pixels), alpha factor. tint multiplies, add*alpha is added. */
void ka_warp(float *dst,int W,int H,int x0,int y0,int x1,int y1,const uint8_t *a,int aw,int ah,const uint8_t *b,int bw,int bh,
  float mix,const double *m,const float *grid,int gw,int gh,const float *tint,const float *add,float alpha,int opaque,const uint8_t *occ,int ow,int oh){
  v4 T={tint[0],tint[1],tint[2],1.f}; float rbx=b?(float)bw/aw:0,rby=b?(float)bh/ah:0;
  float gx=gw>1?(gw-1)/(float)aw:0,gy=gh>1?(gh-1)/(float)ah:0;
  for(int y=y0;y<y1;y++){ float *o=dst+4*((size_t)y*W+x0); float U0=0,V0=0,A0=0,U1=0,V1=0,A1=0; int first=1;
    for(int xs=x0;xs<x1;xs+=8){                    /* position, warp and alpha at every 8th pixel, straight between */
      for(int e=first?0:1;e<2;e++){ double X=xs+8*e+.5;
        float u=(float)(m[0]*X+m[1]*(y+.5)+m[2]), v=(float)(m[3]*X+m[4]*(y+.5)+m[5]), al=alpha;
        if(grid){ float p=u*gx,q=v*gy; p=p<0?0:(p>gw-1.001f?gw-1.001f:p); q=q<0?0:(q>gh-1.001f?gh-1.001f:q);
          int i=(int)p,j=(int)q; float fx=p-i,fy=q-j; const float *g=grid+3*((size_t)j*gw+i),*g2=g+3*gw;
          float w00=(1-fx)*(1-fy),w01=fx*(1-fy),w10=(1-fx)*fy,w11=fx*fy;
          al*=g[2]*w00+g[5]*w01+g2[2]*w10+g2[5]*w11;
          u+=g[0]*w00+g[3]*w01+g2[0]*w10+g2[3]*w11; v+=g[1]*w00+g[4]*w01+g2[1]*w10+g2[4]*w11; }
        if(e){ U1=u;V1=v;A1=al; } else { U0=u;V0=v;A0=al; } }
      first=0;
      float du=(U1-U0)*.125f,dv=(V1-V0)*.125f,da=(A1-A0)*.125f,u=U0,v=V0,al=A0; int n=x1-xs<8?x1-xs:8;
      int skip=(A0<.004f&&A1<.004f)||(!opaque&&((u<-4&&U1<-4)||(v<-4&&V1<-4)||(u>aw+4&&U1>aw+4)||(v>ah+4&&V1>ah+4)));
      if(!skip&&occ){ int any=0;                   /* tiles of 8x8 sprite pixels with nothing in or near them */
        for(int k=0;k<3;k++){ int i=ci((int)(U0+(U1-U0)*k*.5f)>>3,ow-1),j=ci((int)(V0+(V1-V0)*k*.5f)>>3,oh-1); any|=occ[(size_t)j*ow+i]; }
        skip=!any; }
      if(!skip) for(int x=0;x<n;x++,u+=du,v+=dv,al+=da){
        v4 c=samp(a,aw,ah,u-.5f,v-.5f,opaque);
        if(b&&mix>.01f){ v4 d=samp(b,bw,bh,u*rbx-.5f,v*rby-.5f,opaque); c+=(d-c)*mix; }
        float ca=c[3]*al*(1.f/255); if(ca<.0015f) continue;
        v4 d; memcpy(&d,o+4*x,16); v4 A={add[0]*ca,add[1]*ca,add[2]*ca,0};
        d=d*(1.f-ca)+c*T*al+A; memcpy(o+4*x,&d,16); }
      o+=32; U0=U1;V0=V1;A0=A1; } } }
/* low-resolution RGBA float layer, bilinear: mode 0 = add rgb*gain, 1 = premultiplied over (a 0..1) */
void ka_low(float *dst,int W,int H,const float *lo,int lw,int lh,float gain,int mode){
  float sx=(float)lw/W,sy=(float)lh/H;
  for(int y=0;y<H;y++){ float q=(y+.5f)*sy-.5f; q=q<0?0:(q>lh-1.001f?lh-1.001f:q); int j=(int)q; float fy=q-j; float *o=dst+4*(size_t)y*W;
    const float *r0=lo+4*(size_t)j*lw,*r1=r0+(lh>1?4*lw:0);
    for(int x=0;x<W;x++,o+=4){ float p=(x+.5f)*sx-.5f; p=p<0?0:(p>lw-1.001f?lw-1.001f:p); int i=(int)p; float fx=p-i;
      v4 a,b,c,d,o4; memcpy(&a,r0+4*i,16); memcpy(&b,r0+4*i+4,16); memcpy(&c,r1+4*i,16); memcpy(&d,r1+4*i+4,16);
      a+=(b-a)*fx; c+=(d-c)*fx; a+=(c-a)*fy; memcpy(&o4,o,16);
      if(mode) o4=o4*(1.f-a[3]*gain)+a*gain; else o4+=a*gain; memcpy(o,&o4,16); } } }
/* cairo ARGB32 surface (B G R A bytes, premultiplied) of the same size. mode 0 over, 1 add */
void ka_cairo(float *dst,int W,int H,const uint8_t *s,int stride,float gain,int mode){
  for(int y=0;y<H;y++){ const uint8_t *p=s+(size_t)y*stride; float *o=dst+4*(size_t)y*W;
    for(int x=0;x<W;x++,p+=4,o+=4){ if(!(p[0]|p[1]|p[2]|p[3])) continue; float k=mode?1.f:1.f-p[3]*gain/255.f;
      o[0]=o[0]*k+p[2]*gain; o[1]=o[1]*k+p[1]*gain; o[2]=o[2]*k+p[0]*gain; } } }
/* mean of n samples along (mx,my) + radial (px-cx)*rad; src and dst are different buffers */
void ka_blur(float *dst,const float *src,int W,int H,float mx,float my,float cx,float cy,float rad,int n){
  for(int y=0;y<H;y++){ float *o=dst+4*(size_t)y*W;
    for(int x=0;x<W;x++,o+=4){ float vx=mx+(x-cx)*rad,vy=my+(y-cy)*rad; v4 s={0,0,0,0};
      for(int i=0;i<n;i++){ float k=(i+.5f)/n-.5f; v4 q; memcpy(&q,src+4*((size_t)ci((int)(y+vy*k+.5f),H-1)*W+ci((int)(x+vx*k+.5f),W-1)),16); s+=q; }
      s/=(float)n; memcpy(o,&s,16); } } }
/* mean of b x b blocks, minus a threshold, for bloom */
void ka_down(const float *src,int W,int H,float *lo,int lw,int lh,float thr){
  int b=W/lw; float inv=1.f/(b*b);
  for(int j=0;j<lh;j++) for(int i=0;i<lw;i++){ v4 s={0,0,0,0};
    for(int y=j*b;y<j*b+b;y++){ const float *p=src+4*((size_t)y*W+i*b); for(int x=0;x<b;x++,p+=4){ v4 q; memcpy(&q,p,16); s+=q; } }
    s=s*inv-thr; float *o=lo+4*((size_t)j*lw+i); for(int k=0;k<4;k++) o[k]=s[k]>0?(s[k]>400?400:s[k]):0; } }
/* lut[3][1024] covers 0..340; fade blends to col; vignette, grain and a half-level dither against banding */
static float NT[65536+4096]; static int NTR=0;
void ka_out(const float *src,int W,int H,uint8_t *out,const float *lut,float sat,float gain,float vig,float grain,uint32_t seed,
  float fade,const float *col){
  const float K=1023.f/340.f; uint32_t r=88172645u;
  if(!NTR){ for(int i=0;i<65536+4096;i++){ r^=r<<13; r^=r>>17; r^=r<<5; NT[i]=(r>>8)/16777216.f; } NTR=1; }
  v4 LW={.299f,.587f,.114f,0};
  for(int y=0;y<H;y++){ float dy=((y+.5f)/H-.5f)*1.5f; const float *p=src+4*(size_t)y*W; uint8_t *o=out+3*(size_t)y*W;
    uint32_t h=(y*2654435761u)^(seed*40503u*65537u); h^=h>>15; h*=2246822519u; h^=h>>13;
    const float *n1=NT+(h&65535),*n2=NT+((h>>11)&65535);
    for(int x=0;x<W;x++,p+=4,o+=3){ float dx=((x+.5f)/W-.5f)*1.5f, v=gain*(1.f-vig*(dx*dx+dy*dy)*1.3f);
      v4 c; memcpy(&c,p,16); c*=v*K; v4 l=c*LW; float L=l[0]+l[1]+l[2]; c=L+(c-L)*sat;
      for(int k=0;k<4;k++) c[k]=c[k]<0?0:(c[k]>1022.99f?1022.99f:c[k]);
      float g=(n2[x&4095]-.5f)*grain+n1[x&4095];
      for(int k=0;k<3;k++){ int i=(int)c[k]; const float *t=lut+1024*k+i; float z=t[0]+(t[1]-t[0])*(c[k]-i);
        z+=(col[k]-z)*fade+g; o[k]=z<0?0:(z>255?255:(uint8_t)z); } } } }
"""

F, I, U = ctypes.c_float, ctypes.c_int, ctypes.c_uint32


def _compile():
    key = hashlib.sha1((SRC + os.uname().nodename + os.uname().machine).encode()).hexdigest()[:12]
    so = CACHE / f"ka_{key}.so"
    if not so.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        c, tmp = CACHE / f"ka_{key}.{os.getpid()}.c", CACHE / f"ka_{key}.{os.getpid()}.so"
        c.write_text(SRC)
        r = subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", str(tmp), str(c), "-lm"],
                           capture_output=True, text=True)
        if r.returncode:                                   # a mistake in SRC must be seen, not hidden by the slow fallback
            raise SyntaxError(f"ka_native C source: {r.stderr[:1500]}")
        c.unlink()
        tmp.replace(so)
    return ctypes.CDLL(str(so))


LIB = None
if not os.environ.get("KEYART_NUMPY"):
    try:
        LIB = _compile()
    except OSError as e:
        print("lib_keyart: no C kernel, slow numpy fallback:", e, flush=True)


def _p(a):
    return None if a is None else a.ctypes.data_as(ctypes.c_void_p)


def _f(a):
    return np.ascontiguousarray(a, np.float32)


ONE, ZERO = np.ones(3, np.float32), np.zeros(3, np.float32)


def warp(dst, a, m, b=None, mix=0., grid=None, tint=ONE, add=ZERO, alpha=1., opaque=False, box=None, occ=None):
    """Draw picture a (+ smaller level b, blended by mix) through the affine m (output px → px of a, 6 numbers)."""
    H, W = dst.shape[:2]
    x0, y0, x1, y1 = box or (0, 0, W, H)
    x0, y0, x1, y1 = max(0, int(x0)), max(0, int(y0)), min(W, int(x1)), min(H, int(y1))
    if x1 <= x0 or y1 <= y0 or alpha <= 0:
        return
    m, tint, add = np.ascontiguousarray(m, np.float64), _f(tint), _f(add)
    grid = None if grid is None else _f(grid)
    if LIB is None:
        return _np_warp(dst, a, m, grid, tint, add, alpha, opaque, (x0, y0, x1, y1))
    gh, gw = grid.shape[:2] if grid is not None else (0, 0)
    LIB.ka_warp(_p(dst), I(W), I(H), I(x0), I(y0), I(x1), I(y1), _p(a), I(a.shape[1]), I(a.shape[0]), _p(b),
                I(b.shape[1] if b is not None else 0), I(b.shape[0] if b is not None else 0), F(mix), _p(m), _p(grid), I(gw),
                I(gh), _p(tint), _p(add), F(alpha), I(int(opaque)), _p(occ),
                I(occ.shape[1] if occ is not None else 0), I(occ.shape[0] if occ is not None else 0))


def low(dst, lo, gain=1., over=False):
    """Bilinear blow-up of a small float RGBA layer: added, or (over) premultiplied over with alpha 0..1."""
    H, W = dst.shape[:2]
    lo = _f(lo)
    if LIB is None:
        up = _np_resize(lo, W, H)
        dst[:] = dst * (1 - up[..., 3:] * gain) + up * gain if over else dst + up * gain
        return
    LIB.ka_low(_p(dst), I(W), I(H), _p(lo), I(lo.shape[1]), I(lo.shape[0]), F(gain), I(int(over)))


def cairo_over(dst, surface, gain=1., add=False):
    surface.flush()
    H, W = dst.shape[:2]
    buf = np.frombuffer(surface.get_data(), np.uint8)
    if LIB is None:
        s = buf.reshape(H, surface.get_stride(), order="C")[:, :W * 4].reshape(H, W, 4).astype(np.float32)
        k = 1. if add else 1 - s[..., 3:] * gain / 255
        dst[..., :3] = dst[..., :3] * k + s[..., 2::-1] * gain
        return
    LIB.ka_cairo(_p(dst), I(W), I(H), _p(buf), I(surface.get_stride()), F(gain), I(int(add)))


def blur(dst, mx=0., my=0., cx=0., cy=0., radial=0., n=14):
    """Motion blur of the whole frame along (mx, my) px, or zoom blur (radial = part of the distance to cx, cy)."""
    H, W = dst.shape[:2]
    src = dst.copy()
    if LIB is None:
        Y, X = np.mgrid[:H, :W]
        s = np.zeros_like(src)
        for i in range(n):
            k = (i + .5) / n - .5
            s += src[np.clip((Y + (my + (Y - cy) * radial) * k + .5).astype(int), 0, H - 1),
                     np.clip((X + (mx + (X - cx) * radial) * k + .5).astype(int), 0, W - 1)]
        dst[:] = s / n
        return
    LIB.ka_blur(_p(dst), _p(src), I(W), I(H), F(mx), F(my), F(cx), F(cy), F(radial), I(n))


def down(src, lw, lh, thr):
    H, W = src.shape[:2]
    if LIB is None:
        b = W // lw
        return np.clip(src[:lh * b, :lw * b].reshape(lh, b, lw, b, 4).mean((1, 3)) - thr, 0, 400).astype(np.float32)
    lo = np.empty((lh, lw, 4), np.float32)
    LIB.ka_down(_p(src), I(W), I(H), _p(lo), I(lw), I(lh), F(thr))
    return lo


def out(src, lut, sat=1., gain=1., vig=0., grain=0., seed=0, fade=0., col=ZERO):
    """Grade the float frame → uint8 RGB [H, W, 3] (a new array)."""
    H, W = src.shape[:2]
    lut, col = _f(lut), _f(col)
    o = np.empty((H, W, 3), np.uint8)
    if LIB is None:
        Y, X = np.mgrid[:H, :W].astype(np.float32)
        v = gain * (1 - vig * 1.3 * ((((X + .5) / W - .5) * 1.5) ** 2 + (((Y + .5) / H - .5) * 1.5) ** 2))
        c = src[..., :3] * v[..., None]
        L = (c @ np.array((.299, .587, .114), np.float32))[..., None]
        c = np.clip((L + (c - L) * sat) * 1023 / 340, 0, 1023).astype(np.int32)
        z = np.stack([lut[k][c[..., k]] for k in range(3)], -1)
        return np.clip(z + (col - z) * fade + .5, 0, 255).astype(np.uint8)
    LIB.ka_out(_p(src), I(W), I(H), _p(o), _p(lut), F(sat), F(gain), F(vig), F(grain), U(seed & 0xffffffff), F(fade), _p(col))
    return o


# ------------------------------------------------------------------ numpy fallback
def _np_resize(lo, W, H):
    from scipy import ndimage as nd
    h, w = lo.shape[:2]
    Y, X = np.mgrid[:H, :W].astype(np.float32)
    co = [(Y + .5) * h / H - .5, (X + .5) * w / W - .5]
    return np.stack([nd.map_coordinates(lo[..., k], co, order=1, mode="nearest") for k in range(lo.shape[2])], -1)


def _np_warp(dst, a, m, grid, tint, add, alpha, opaque, box):
    from scipy import ndimage as nd
    x0, y0, x1, y1 = box
    Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32) + .5
    u, v, al = m[0] * X + m[1] * Y + m[2], m[3] * X + m[4] * Y + m[5], alpha
    if grid is not None:
        gh, gw = grid.shape[:2]
        co = [v * (gh - 1) / a.shape[0], u * (gw - 1) / a.shape[1]]
        g = [nd.map_coordinates(grid[..., k], co, order=1, mode="nearest") for k in range(3)]
        u, v, al = u + g[0], v + g[1], alpha * g[2][..., None]
    mode = "nearest" if opaque else "constant"
    c = np.stack([nd.map_coordinates(a[..., k].astype(np.float32), [v - .5, u - .5], order=1, mode=mode) for k in range(4)], -1)
    ca = c[..., 3:] / 255 * al
    d = dst[y0:y1, x0:x1]
    d[..., :3] = d[..., :3] * (1 - ca) + c[..., :3] * tint * al + add * ca
