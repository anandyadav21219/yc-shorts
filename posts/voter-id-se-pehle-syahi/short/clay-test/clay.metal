// Clay stop-motion test: a 1951 voter scrubs his inked finger at a tap, lifts it, the stain is still there.
// Pure local render: SDF ray marching on the Mac GPU (Metal). No images, no network.
#include <metal_stdlib>
using namespace metal;

struct Uni { float time; float poseT; float frame; float samples; float width; float height; float aperture; float tileY; };

struct Pose {
  float4 camP, camT;
  float4 shL, elL, wrL, fL, nL, sL, thL;
  float4 shR, elR, wrR, fR, nR, sR, thR;
  float4 torsoB, torsoT;
  float4 head, hc0, hc1, hc2;
  float4 lookT, face, misc, water, face2;
};

// ---------------------------------------------------------------- helpers
inline float smin(float a, float b, float k) { float h = clamp(0.5 + 0.5 * (b - a) / k, 0.0, 1.0); return mix(b, a, h) - k * h * (1.0 - h); }
inline void add(thread float2& r, float d, float m) { if (d < r.x) r = float2(d, m); }
inline void addS(thread float2& r, float d, float m, float k) {
  float h = clamp(0.5 + 0.5 * (d - r.x) / k, 0.0, 1.0);
  float nd = mix(d, r.x, h) - k * h * (1.0 - h);
  r = float2(nd, d < r.x ? m : r.y);
}
inline float sdCapsule(float3 p, float3 a, float3 b, float r) { float3 pa = p - a, ba = b - a; float h = clamp(dot(pa, ba) / dot(ba, ba), 0.0, 1.0); return length(pa - ba * h) - r; }
inline float sdBox(float3 p, float3 b) { float3 q = abs(p) - b; return length(max(q, 0.0)) + min(max(q.x, max(q.y, q.z)), 0.0); }
inline float sdRoundBox(float3 p, float3 b, float r) { float3 q = abs(p) - b + r; return length(max(q, 0.0)) + min(max(q.x, max(q.y, q.z)), 0.0) - r; }
inline float sdEllipsoid(float3 p, float3 r) { float k0 = length(p / r); float k1 = length(p / (r * r)); return k0 * (k0 - 1.0) / max(k1, 1e-5); }
inline float sdRoundCone(float3 p, float3 a, float3 b, float r1, float r2) {
  float3 ba = b - a; float l2 = dot(ba, ba); float rr = r1 - r2; float a2 = l2 - rr * rr; float il2 = 1.0 / l2;
  float3 pa = p - a; float y = dot(pa, ba); float z = y - l2; float3 xv = pa * l2 - ba * y; float x2 = dot(xv, xv);
  float y2 = y * y * l2; float z2 = z * z * l2; float k = sign(rr) * rr * rr * x2;
  if (sign(z) * a2 * z2 > k) return sqrt(x2 + z2) * il2 - r2;
  if (sign(y) * a2 * y2 < k) return sqrt(x2 + y2) * il2 - r1;
  return (sqrt(x2 * a2 * il2) + y * rr) * il2 - r1;
}
inline float hash1(float n) { return fract(sin(n) * 43758.5453123); }
inline float hash3(float3 p) { return fract(sin(dot(p, float3(127.1, 311.7, 74.7))) * 43758.5453); }
float vnoise(float3 x) {
  float3 i = floor(x); float3 f = fract(x); f = f * f * (3.0 - 2.0 * f);
  float a = hash3(i), b = hash3(i + float3(1, 0, 0)), c = hash3(i + float3(0, 1, 0)), d = hash3(i + float3(1, 1, 0));
  float e = hash3(i + float3(0, 0, 1)), g = hash3(i + float3(1, 0, 1)), h = hash3(i + float3(0, 1, 1)), k = hash3(i + float3(1, 1, 1));
  return mix(mix(mix(a, b, f.x), mix(c, d, f.x), f.y), mix(mix(e, g, f.x), mix(h, k, f.x), f.y), f.z);
}
float fbm(float3 p) { float a = 0.5, s = 0.0; for (int i = 0; i < 4; i++) { s += a * vnoise(p); p = p * 2.03 + float3(1.7, 9.2, 3.1); a *= 0.5; } return s; }

// thumbprints pressed into the clay: concentric ridges in some cells
float prints(float3 p) {
  float sc = 11.0; float3 c = p * sc; float3 i = floor(c); float3 fr = fract(c);
  float best = 10.0; float3 bid = float3(0);
  for (int z = -1; z <= 1; z++) for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) {
    float3 g = float3(x, y, z);
    float3 o = float3(hash3(i + g), hash3(i + g + 13.1), hash3(i + g + 27.7));
    float3 v = g + o - fr; float d = dot(v, v);
    if (d < best) { best = d; bid = i + g; }
  }
  float r = sqrt(best) / sc;
  float on = step(0.65, hash3(bid + 5.3));
  return on * sin(r * 900.0) * smoothstep(0.03, 0.006, r);
}

// ---------------------------------------------------------------- scene pieces
// materials
#define M_FLOOR 1.0
#define M_WALL 2.0
#define M_SKIN 3.0
#define M_KURTA 4.0
#define M_WHITE 5.0
#define M_PUPIL 6.0
#define M_HAIR 7.0
#define M_BRASS 8.0
#define M_WATER 9.0
#define M_LIP 11.0
#define M_DARK 12.0
#define M_FRAME 13.0
#define M_BUTTON 14.0
#define M_BG1 15.0
#define M_BG2 16.0
#define M_STONE 17.0
#define M_EYE 18.0
#define M_INK 19.0

void bgPerson(thread float2& r, float3 p, float3 base, float matK, float h, float capOn) {
  float3 q = p - base;
  float bb = sdBox(q - float3(0, 0.95 * h, 0), float3(0.32, 1.0 * h, 0.3));
  if (bb > r.x) return;
  float body = sdRoundCone(q, float3(0, 0.55 * h, 0), float3(0, 1.33 * h, 0), 0.2, 0.165);
  body = smin(body, sdCapsule(q, float3(-0.17, 1.36 * h, 0), float3(0.17, 1.36 * h, 0), 0.065), 0.06);
  body = smin(body, sdCapsule(q, float3(-0.2, 1.33 * h, 0), float3(-0.22, 0.98 * h, 0.02), 0.05), 0.03);
  body = smin(body, sdCapsule(q, float3(0.2, 1.33 * h, 0), float3(0.22, 0.98 * h, 0.02), 0.05), 0.03);
  add(r, body, matK);
  float legs = min(sdCapsule(q, float3(-0.07, 0.6 * h, 0), float3(-0.07, 0.06, 0), 0.058), sdCapsule(q, float3(0.07, 0.6 * h, 0), float3(0.07, 0.06, 0), 0.058));
  add(r, legs, M_WHITE);
  float3 hc = q - float3(0, 1.6 * h, 0);
  add(r, sdEllipsoid(hc, float3(0.15, 0.17, 0.15)), M_SKIN);
  add(r, sdCapsule(q, float3(-0.22, 0.98 * h, 0.02), float3(-0.22, 0.9 * h, 0.03), 0.034), M_SKIN);
  add(r, sdCapsule(q, float3(0.22, 0.98 * h, 0.02), float3(0.22, 0.9 * h, 0.03), 0.034), M_SKIN);
  float hair = max(sdEllipsoid(hc - float3(0, 0.015, 0), float3(0.157, 0.172, 0.157)), -(hc.y + 0.06));
  addS(r, hair, M_HAIR, 0.01);
  if (capOn > 0.5) {
    float3 c = hc - float3(0, 0.13, 0); c.x *= 1.0 + max(c.y, 0.0) * 5.0;
    add(r, sdRoundBox(c, float3(0.14, 0.055, 0.17), 0.03), M_WHITE);
  } else {
    // turban
    float tb = sdEllipsoid(hc - float3(0, 0.1, 0), float3(0.175, 0.11, 0.175));
    add(r, tb, M_BG2 + 10.0);
  }
}

void handSDF(thread float2& r, float3 p, constant Pose& P, bool left) {
  float3 w = left ? P.wrL.xyz : P.wrR.xyz;
  float3 f = left ? P.fL.xyz : P.fR.xyz;
  float3 n = left ? P.nL.xyz : P.nR.xyz;
  float3 s = left ? P.sL.xyz : P.sR.xyz;
  float3 th = left ? P.thL.xyz : P.thR.xyz;
  float3 d = p - w; float3 q = float3(dot(d, f), dot(d, n), dot(d, s));
  float palm = sdRoundBox(q - float3(0.05, 0.0, 0.0), float3(0.046, 0.017, 0.041), 0.016);
  float curl = sdRoundBox(q - float3(0.097, -0.016, -0.017), float3(0.021, 0.021, 0.03), 0.017);
  float3 kn = w + f * 0.092 + s * 0.026 + n * 0.002;
  float3 tip = kn + f * 0.088;
  float idx = sdCapsule(p, kn, tip, 0.0168);
  float3 tb = w + f * 0.028 - n * 0.01 + s * 0.04;
  float thumb = sdCapsule(p, tb, th, 0.0175);
  float dd = smin(palm, curl, 0.016);
  dd = smin(dd, idx, 0.012);
  dd = smin(dd, thumb, 0.014);
  addS(r, dd, M_SKIN, 0.012);
}

void headSDF(thread float2& r, float3 p, constant Pose& P) {
  float3 H = P.head.xyz; float3 d = p - H;
  float3 q = float3(dot(d, P.hc0.xyz), dot(d, P.hc1.xyz), dot(d, P.hc2.xyz));
  float hd = sdEllipsoid(q, float3(0.165, 0.19, 0.165));
  hd = smin(hd, sdEllipsoid(q - float3(0, -0.085, 0.025), float3(0.135, 0.11, 0.13)), 0.05);
  // cheeks
  hd = smin(hd, sdEllipsoid(float3(abs(q.x), q.y, q.z) - float3(0.075, -0.045, 0.11), float3(0.05, 0.045, 0.04)), 0.03);
  hd = smin(hd, sdEllipsoid(q - float3(0, -0.02, 0.165), float3(0.037, 0.056, 0.046)), 0.025);
  hd = smin(hd, sdEllipsoid(float3(abs(q.x), q.y, q.z) - float3(0.163, -0.01, 0.0), float3(0.026, 0.05, 0.03)), 0.015);
  add(r, hd, M_SKIN);

  float lidY = P.face.x;
  float3 lt = P.lookT.xyz - H; float3 ltl = float3(dot(lt, P.hc0.xyz), dot(lt, P.hc1.xyz), dot(lt, P.hc2.xyz));
  for (int e = 0; e < 2; e++) {
    float sx = e == 0 ? -1.0 : 1.0;
    float3 ec = float3(0.062 * sx, 0.045, 0.128);
    float3 qe = q - ec;
    add(r, sdEllipsoid(qe, float3(0.04, 0.046, 0.036)), M_EYE);
    float3 dir = normalize(ltl - ec);
    float3 pc = ec + dir * 0.03;
    add(r, length(q - pc) - 0.0165, M_PUPIL);
    // upper lid: skin cap over the eye above lidY, tilted by brow mood
    float tilt = P.face2.x * sx;
    float lid = max(sdEllipsoid(qe, float3(0.044, 0.05, 0.04)), -(qe.y - lidY + tilt * qe.x));
    addS(r, lid, M_SKIN, 0.004);
    // brows
    float3 bi = float3(0.024 * sx, 0.1 + P.face.y, 0.158);
    float3 bo = float3(0.104 * sx, 0.097 + P.face.z, 0.128);
    add(r, sdCapsule(q, bi, bo, 0.0135), M_HAIR);
  }
  // moustache
  float3 qa = float3(abs(q.x), q.y, q.z);
  float mu = sdCapsule(qa, float3(0.006, -0.083, 0.172), float3(0.072, -0.112 + P.face.w * 0.3, 0.142), 0.017);
  addS(r, mu, M_HAIR, 0.008);
  // mouth line and gasp
  float mc = P.face.w;
  float lip = sdCapsule(qa, float3(0.0, -0.142, 0.151), float3(0.044, -0.137 + mc, 0.137), 0.0085);
  float gasp = sdEllipsoid(q - float3(0, -0.145, 0.146), float3(0.02, 0.022 * P.face2.y + 0.001, 0.012));
  add(r, min(lip, gasp), M_LIP);
  // gandhi cap
  // gandhi cap: a folded boat shape with a soft central ridge
  float3 c = q - float3(0, 0.185, -0.025);
  float cap = sdRoundBox(c, float3(0.15, 0.07, 0.175), 0.03);
  cap = -smin(-cap, -(abs(c.x) * 0.55 + c.y - 0.085), 0.02);
  cap = max(cap, -(c.y + 0.062));
  add(r, cap, M_WHITE);
  // hair at sides and back
  float hair = max(sdEllipsoid(q - float3(0, 0.02, -0.012), float3(0.171, 0.16, 0.171)), q.z - 0.03);
  hair = max(hair, -(q.y + 0.07));
  addS(r, hair, M_HAIR, 0.008);
}

void character(thread float2& r, float3 p, constant Pose& P) {
  float3 B = P.torsoB.xyz, T = P.torsoT.xyz;
  // legs and feet
  float legs = min(sdCapsule(p, B + float3(-0.075, 0.05, 0), float3(0.075, 0.06, 0.0), 0.064),
                   sdCapsule(p, B + float3(0.075, 0.05, 0), float3(0.225, 0.06, 0.0), 0.064));
  add(r, legs, M_WHITE);
  float feet = min(sdEllipsoid(p - float3(0.075, 0.035, 0.06), float3(0.055, 0.035, 0.1)), sdEllipsoid(p - float3(0.225, 0.035, 0.06), float3(0.055, 0.035, 0.1)));
  add(r, feet, M_SKIN);
  // kurta
  float k = sdRoundCone(p, B, T, 0.2, 0.162);
  k = smin(k, sdCapsule(p, P.shR.xyz, P.shL.xyz, 0.068), 0.08);
  float3 sleL = mix(P.elL.xyz, P.wrL.xyz, 0.5), sleR = mix(P.elR.xyz, P.wrR.xyz, 0.5);
  k = smin(k, sdCapsule(p, P.shL.xyz, P.elL.xyz, 0.057), 0.04);
  k = smin(k, sdCapsule(p, P.shR.xyz, P.elR.xyz, 0.057), 0.04);
  k = smin(k, sdRoundCone(p, P.elL.xyz, sleL, 0.054, 0.048), 0.02);
  k = smin(k, sdRoundCone(p, P.elR.xyz, sleR, 0.054, 0.048), 0.02);
  // collar
  float3 nb = T + float3(0, 0.055, 0.0);
  float3 cq = p - nb; float2 tq = float2(length(cq.xz) - 0.072, cq.y);
  k = smin(k, length(tq) - 0.022, 0.015);
  add(r, k, M_KURTA);
  // buttons
  float3 up = normalize(T - B);
  for (int i = 0; i < 3; i++) {
    float3 bp = T + up * (-0.03 - 0.075 * float(i)) + float3(0, 0, 0.17 + 0.008 * float(i));
    add(r, length(p - bp) - 0.012, M_BUTTON);
  }
  // neck and forearms
  float sk = sdCapsule(p, T + float3(0, 0.03, 0), P.head.xyz + float3(0, -0.12, -0.02), 0.062);
  sk = min(sk, sdCapsule(p, sleL, P.wrL.xyz, 0.034));
  sk = min(sk, sdCapsule(p, sleR, P.wrR.xyz, 0.034));
  addS(r, sk, M_SKIN, 0.01);
  // hands
  if (length(p - (P.wrL.xyz + P.fL.xyz * 0.09)) < 0.2 + r.x) handSDF(r, p, P, true);
  if (length(p - (P.wrR.xyz + P.fR.xyz * 0.09)) < 0.2 + r.x) handSDF(r, p, P, false);
  // head
  if (length(p - P.head.xyz) < 0.32 + r.x) headSDF(r, p, P);
}

float2 mapScene(float3 p, constant Pose& P) {
  float2 r = float2(1e5, 0.0);
  add(r, p.y, M_FLOOR);
  float wall = p.z + 1.3;
  float door = sdBox(p - float3(0.84, 0.8, -1.3), float3(0.27, 0.8, 0.3));
  wall = max(wall, -door);
  add(r, wall, M_WALL);
  add(r, p.z + 1.95, M_DARK);
  float fr = sdRoundBox(p - float3(0.84, 0.82, -1.27), float3(0.34, 0.87, 0.05), 0.015);
  fr = max(fr, -sdBox(p - float3(0.84, 0.78, -1.27), float3(0.27, 0.8, 0.2)));
  add(r, fr, M_FRAME);
  bgPerson(r, p, float3(0.9, 0, -0.95), M_BG1, 1.0, 1.0);
  bgPerson(r, p, float3(1.22, 0, -1.12), M_BG2, 0.97, 0.0);

  // standpipe, tap, basin, water
  float3 tp = float3(-0.34, 0, 0.24);
  float sb = sdBox(p - float3(-0.2, 0.62, 0.24), float3(0.3, 0.64, 0.2));
  if (sb < r.x) {
    add(r, sdRoundBox(p - float3(tp.x, 0.52, tp.z), float3(0.075, 0.52, 0.075), 0.022), M_STONE);
    float br = sdCapsule(p, float3(tp.x, 0.98, tp.z), float3(tp.x, 1.16, tp.z), 0.02);
    br = smin(br, sdCapsule(p, float3(tp.x, 1.16, tp.z), float3(-0.1, 1.16, tp.z), 0.017), 0.02);
    br = smin(br, sdCapsule(p, float3(-0.1, 1.16, tp.z), float3(-0.087, 1.112, tp.z), 0.018), 0.015);
    br = min(br, sdCapsule(p, float3(-0.24, 1.16, tp.z), float3(-0.24, 1.21, tp.z), 0.009));
    br = min(br, sdCapsule(p, float3(-0.24, 1.215, tp.z - 0.05), float3(-0.24, 1.215, tp.z + 0.05), 0.012));
    add(r, br, M_BRASS);
    float basin = sdRoundBox(p - float3(-0.18, 0.07, 0.24), float3(0.22, 0.07, 0.16), 0.025);
    basin = max(basin, -sdRoundBox(p - float3(-0.15, 0.13, 0.24), float3(0.15, 0.07, 0.11), 0.02));
    add(r, basin, M_STONE);
    add(r, max(sdBox(p - float3(-0.15, 0.08, 0.24), float3(0.15, 0.02, 0.11)), 0.0) , M_WATER);
    float wx = P.water.x, wz = P.water.y, seed = P.misc.z;
    float wob = 0.0025 * sin(p.y * 70.0 + seed * 2.3) + 0.0015 * sin(p.y * 150.0 - seed * 5.1);
    float ws = sdCapsule(p, float3(wx, 1.105, wz), float3(wx, 0.13, wz), 0.0115 + wob + 0.004 * smoothstep(0.5, 0.15, p.y));
    // drops flung off the scrubbing hands
    float sc = P.misc.y;
    for (int i = 0; i < 7; i++) {
      float fi = float(i) + seed * 7.0;
      float3 dp = float3(wx + (hash1(fi * 3.1) - 0.5) * 0.24, 0.93 + (hash1(fi * 5.7)) * 0.12, wz + (hash1(fi * 1.9) - 0.5) * 0.2);
      ws = min(ws, length(p - dp) - (0.004 + 0.004 * hash1(fi * 9.3)) * sc);
    }
    add(r, ws, M_WATER);
  }
  float bc = sdBox(p - float3(0.12, 1.0, 0.15), float3(0.5, 1.05, 0.45));
  if (bc < r.x) character(r, p, P);
  return r;
}

// ---------------------------------------------------------------- pose (one thread per frame)
inline float easeOutBack(float x) { float c1 = 1.25, c3 = c1 + 1.0; float y = x - 1.0; return 1.0 + c3 * y * y * y + c1 * y * y; }
float3 ik(float3 S, float3 W, float a, float b, float3 pole) {
  float3 dv = W - S; float L = clamp(length(dv), 0.01, a + b - 0.002); float3 dn = normalize(dv);
  float x = (a * a - b * b + L * L) / (2.0 * L); float h = sqrt(max(a * a - x * x, 0.0));
  float3 pd = normalize(pole - dn * dot(pole, dn));
  return S + dn * x + pd * h;
}
float3x3 rotM(float yaw, float pitch, float roll) {
  float ca = cos(yaw), sa = sin(yaw), cb = cos(pitch), sb = sin(pitch), cc = cos(roll), sc = sin(roll);
  float3x3 Ry = float3x3(float3(ca, 0, -sa), float3(0, 1, 0), float3(sa, 0, ca));
  float3x3 Rx = float3x3(float3(1, 0, 0), float3(0, cb, sb), float3(0, -sb, cb));
  float3x3 Rz = float3x3(float3(cc, sc, 0), float3(-sc, cc, 0), float3(0, 0, 1));
  return Ry * Rx * Rz;
}

kernel void poseKernel(device Pose* outP [[buffer(0)]], constant Uni& U [[buffer(1)]], uint id [[thread_position_in_grid]]) {
  if (id > 0) return;
  float T = U.poseT;
  float scrub = 1.0 - smoothstep(2.3, 2.65, T);
  float lraw = clamp((T - 2.45) / 0.6, 0.0, 1.0);
  float lift = easeOutBack(lraw);
  float lc = clamp(lift, 0.0, 1.0);
  float look = smoothstep(2.9, 3.4, T);
  float realize = smoothstep(3.35, 3.6, T) * (1.0 - smoothstep(4.05, 4.35, T));
  float slump = smoothstep(4.05, 4.55, T);
  float blink = (T >= 3.82 && T < 3.9) ? 1.0 : 0.0;
  float rub = sin(T * 6.2831853 * 2.25) * scrub;
  float sp = 1.0 - lc;
  Pose P;

  float3 B = float3(0.15, 0.62, 0.0);
  float3 Tt = float3(0.15, 1.38, 0.0) + float3(-0.05, -0.03, 0.07) * sp + float3(0, -0.035, 0.02) * slump + float3(rub * 0.004, 0, 0);
  P.torsoB = float4(B, 0); P.torsoT = float4(Tt, 0);
  float3 shL = Tt + float3(0.18, 0.05 - 0.028 * slump, 0) + float3(-0.01, 0, 0) * slump;
  float3 shR = Tt + float3(-0.18, 0.05 - 0.028 * slump, 0) + float3(0.01, 0, 0) * slump;

  // head
  float3 H = Tt + float3(0, 0.335, 0.02) + float3(-0.03, -0.035, 0.05) * sp + float3(0, -0.02, 0.03) * slump;
  float yaw = mix(-0.38, 0.2, look) + 0.025 * rub;
  float pitch = mix(0.42, 0.02, look) + 0.22 * slump;
  float roll = mix(0.03, -0.07, look) + 0.06 * slump;
  float3x3 M = rotM(yaw, pitch, roll);
  P.head = float4(H, 0); P.hc0 = float4(M[0], 0); P.hc1 = float4(M[1], 0); P.hc2 = float4(M[2], 0);

  // left (inked) hand
  float3 WL0 = float3(0.07, 1.035, 0.24) + float3(0.006, 0.003, 0) * rub;
  float3 WL1 = float3(0.29, 1.5, 0.38);
  float3 WL = mix(WL0, WL1, lift) + float3(0, 0, 0.07) * sin(3.14159 * lc) + float3(0, -0.035, 0.01) * slump;
  float3 fL = normalize(mix(normalize(float3(-1, -0.12, 0.12)), normalize(float3(-0.12, 1, -0.12)), clamp(lift, 0.0, 1.08)) + float3(0.0, 0.0, 0.25) * slump);
  float3 nL = normalize(mix(float3(0, 1, 0), normalize(float3(0.1, 0.15, -1)), lc));
  nL = normalize(nL - fL * dot(nL, fL));
  float3 sL = cross(fL, nL);
  P.wrL = float4(WL, 0); P.fL = float4(fL, 0); P.nL = float4(nL, 0); P.sL = float4(sL, 0);
  P.thL = float4(WL + fL * 0.083 - nL * 0.03 + sL * 0.004, 0);
  float3 knL = WL + fL * 0.092 + sL * 0.026 + nL * 0.002;

  // right (scrubbing) hand
  float rr = smoothstep(2.35, 2.85, T);
  float3 WR0 = float3(-0.17, 0.975, 0.25) + float3(0.012, 0, 0) * rub;
  float3 WR1 = float3(-0.1, 0.77, 0.12);
  float3 WR = mix(WR0, WR1, rr) + float3(0, 0.03, 0.03) * sin(3.14159 * rr);
  float3 fR = normalize(mix(normalize(float3(1, 0.05, 0)), normalize(float3(0.05, -1, 0.1)), rr));
  float3 nR = normalize(mix(float3(0, -1, 0), float3(-1, 0, 0), rr));
  nR = normalize(nR - fR * dot(nR, fR));
  float3 sR = -cross(fR, nR);
  P.wrR = float4(WR, 0); P.fR = float4(fR, 0); P.nR = float4(nR, 0); P.sR = float4(sR, 0);
  float3 thDef = WR + fR * 0.07 - nR * 0.025 + sR * 0.05;
  float3 thTgt = knL + fL * (0.088 * (0.6 + 0.2 * rub)) + nL * 0.024;
  P.thR = float4(mix(thDef, thTgt, scrub), 0);

  // arms
  P.shL = float4(shL, 0); P.shR = float4(shR, 0);
  P.elL = float4(ik(shL, WL, 0.3, 0.28, normalize(mix(float3(0.8, -0.4, -0.4), float3(0.5, -0.85, 0.15), lc))), 0);
  P.elR = float4(ik(shR, WR, 0.3, 0.28, normalize(float3(-0.8, -0.45, -0.35))), 0);

  // face
  float3 fingerMid = knL + fL * 0.06;
  P.lookT = float4(fingerMid, 0);
  float lidY = mix(0.012, 0.03, realize) - 0.014 * slump;
  lidY = mix(lidY, -0.06, blink);
  float browIn = -0.016 * scrub + 0.022 * realize + 0.026 * slump;
  float browOut = 0.004 * scrub + 0.012 * realize - 0.012 * slump;
  float mouth = -0.004 + 0.006 * realize - 0.016 * slump;
  P.face = float4(lidY, browIn, browOut, mouth);
  P.face2 = float4(-0.12 * scrub + 0.25 * slump, realize, 0, 0);
  float seed = floor(U.frame / 2.0);
  P.misc = float4(rub, scrub, seed, 1.0 + 0.016 * (hash1(seed * 1.37) - 0.5));
  P.water = float4(-0.087, 0.24, 0, 0);

  // camera: slow push in, focus follows the finger
  float cp = smoothstep(0.0, 5.0, T);
  float3 tgt = mix(float3(0.04, 1.26, 0.18), float3(0.17, 1.5, 0.24), cp);
  float dist = mix(3.15, 2.35, cp);
  float3 cdir = normalize(float3(-0.28, 0.1, 1.0));
  float3 cpos = tgt + cdir * dist;
  float3 focusPt = mix(fingerMid, mix(fingerMid, H + float3(0, 0, 0.12), 0.35), look);
  P.camP = float4(cpos, length(focusPt - cpos));
  P.camT = float4(tgt, U.aperture);
  outP[0] = P;
}

// ---------------------------------------------------------------- render
float3 calcNormal(float3 p, constant Pose& P) {
  const float2 k = float2(1, -1); float e = 0.0006;
  return normalize(k.xyy * mapScene(p + k.xyy * e, P).x + k.yyx * mapScene(p + k.yyx * e, P).x +
                   k.yxy * mapScene(p + k.yxy * e, P).x + k.xxx * mapScene(p + k.xxx * e, P).x);
}
float softShadow(float3 ro, float3 rd, constant Pose& P) {
  float res = 1.0, t = 0.01;
  for (int i = 0; i < 56; i++) {
    float h = mapScene(ro + rd * t, P).x;
    res = min(res, 9.0 * h / t);
    t += clamp(h, 0.006, 0.12);
    if (res < 0.002 || t > 4.0) break;
  }
  return clamp(res, 0.0, 1.0);
}
float calcAO(float3 p, float3 n, constant Pose& P) {
  float occ = 0.0, sca = 1.0;
  for (int i = 0; i < 5; i++) { float h = 0.012 + 0.05 * float(i); float d = mapScene(p + n * h, P).x; occ += (h - d) * sca; sca *= 0.8; }
  return clamp(1.0 - 2.2 * occ, 0.0, 1.0);
}
float3 srgb(float3 c) { return pow(c, float3(2.2)); }

float hClay(float3 p, float seed) { return 0.65 * fbm(p * 38.0 + seed * 0.013) + 0.12 * prints(p + seed * 0.0007); }

float3 shade(float3 p, float3 rd, float m, constant Pose& P) {
  float seed = P.misc.z;
  float3 n = calcNormal(p, P);
  int mi = int(m + 0.5);
  float3 base = float3(0.5);
  float spec = 0.1, shin = 20.0, bump = 0.006;
  float hs = seed;
  if (mi == 1) { // sandstone flags
    float2 g = p.xz * float2(2.6, 2.6); float2 fg = abs(fract(g) - 0.5);
    float joint = smoothstep(0.47, 0.49, max(fg.x, fg.y));
    float tone = hash3(float3(floor(g), 1.0));
    base = srgb(float3(0.78, 0.64, 0.48)) * (0.9 + 0.15 * tone) * (1.0 - 0.35 * joint);
    bump = 0.004; hs = 0.0;
  } else if (mi == 2) {
    float lw = fbm(p * 3.0) * 0.6 + fbm(p * 14.0) * 0.4;
    base = p.y < 0.42 ? srgb(float3(0.74, 0.6, 0.45)) : srgb(float3(0.89, 0.74, 0.55)) * (0.9 + 0.18 * lw);
    if (abs(p.y - 0.42) < 0.012) base *= 0.75;
    bump = 0.003; hs = 0.0;
  } else if (mi == 3) { base = srgb(float3(0.66, 0.42, 0.29)); spec = 0.16; shin = 18.0; }
  else if (mi == 4) { base = srgb(float3(0.93, 0.88, 0.76)); spec = 0.06; }
  else if (mi == 5) { base = srgb(float3(0.95, 0.94, 0.9)); spec = 0.08; }
  else if (mi == 6) { base = srgb(float3(0.05, 0.04, 0.04)); spec = 0.6; shin = 90.0; bump = 0.0; }
  else if (mi == 7) { base = srgb(float3(0.15, 0.1, 0.08)); spec = 0.12; bump = 0.01; }
  else if (mi == 8) { base = srgb(float3(0.78, 0.56, 0.22)); spec = 0.9; shin = 50.0; bump = 0.002; }
  else if (mi == 9) { base = srgb(float3(0.62, 0.8, 0.86)); spec = 1.1; shin = 110.0; bump = 0.0; }
  else if (mi == 11) { base = srgb(float3(0.36, 0.14, 0.11)); spec = 0.2; }
  else if (mi == 12) { base = srgb(float3(0.18, 0.14, 0.12)); bump = 0.0; }
  else if (mi == 13) { base = srgb(float3(0.33, 0.5, 0.46)); spec = 0.12; }
  else if (mi == 14) { base = srgb(float3(0.42, 0.29, 0.18)); spec = 0.3; }
  else if (mi == 15) { base = srgb(float3(0.62, 0.6, 0.42)); }
  else if (mi == 16) { base = srgb(float3(0.6, 0.33, 0.28)); }
  else if (mi == 26) { base = srgb(float3(0.85, 0.6, 0.22)); }
  else if (mi == 17) { float t2 = fbm(p * 9.0); base = srgb(float3(0.74, 0.61, 0.45)) * (0.88 + 0.2 * t2); spec = 0.05; }
  else if (mi == 18) { base = srgb(float3(0.97, 0.96, 0.93)); spec = 0.5; shin = 70.0; bump = 0.001; }

  // election ink: a ring across the nail line of the left index finger
  if (mi == 3) {
    float3 kn = P.wrL.xyz + P.fL.xyz * 0.092 + P.sL.xyz * 0.026 + P.nL.xyz * 0.002;
    float3 rel = p - kn; float u = dot(rel, P.fL.xyz) / 0.088;
    float rad = length(rel - P.fL.xyz * dot(rel, P.fL.xyz));
    float edge = 0.05 * (fbm(p * 140.0) - 0.5);
    if (rad < 0.03 && u > 0.6 + edge && u < 0.86 + edge * 0.6) { base = srgb(float3(0.2, 0.13, 0.4)); spec = 0.45; shin = 60.0; mi = 19; }
  }

  if (bump > 0.0) {
    float e = 0.0012; float h0 = hClay(p, hs);
    float3 g = float3(hClay(p + float3(e, 0, 0), hs) - h0, hClay(p + float3(0, e, 0), hs) - h0, hClay(p + float3(0, 0, e), hs) - h0) / e;
    g -= n * dot(g, n);
    n = normalize(n - bump * g);
  }

  float3 L = normalize(float3(-0.55, 0.78, 0.62));
  float3 sunC = float3(1.0, 0.9, 0.76) * 2.6;
  float sh = softShadow(p + n * 0.002, L, P);
  float ao = calcAO(p, n, P);
  float ndl = dot(n, L);
  float wrap = clamp((ndl + 0.35) / 1.35, 0.0, 1.0);
  float diff = mix(clamp(ndl, 0.0, 1.0), wrap, 0.55);
  float3 sky = float3(0.55, 0.62, 0.78) * (0.55 + 0.45 * n.y) * 0.7;
  float3 bounce = float3(0.8, 0.6, 0.42) * clamp(0.5 - 0.5 * n.y, 0.0, 1.0) * 0.35;
  float3 rim = float3(0.9, 0.85, 1.0) * pow(clamp(1.0 + dot(n, rd), 0.0, 1.0), 3.0) * 0.25;
  float3 hcol = normalize(L - rd);
  float sp = pow(clamp(dot(n, hcol), 0.0, 1.0), shin) * spec * sh;
  float interior = p.z < -1.33 ? 0.12 : 1.0;
  float3 col = base * (sunC * diff * sh * interior + (sky + bounce) * ao * (0.4 + 0.6 * interior)) + rim * ao * base * 2.0;
  // subsurface-ish warm glow on skin and clay
  if (mi == 3 || mi == 4) col += base * float3(0.9, 0.35, 0.2) * 0.18 * (1.0 - clamp(ndl, 0.0, 1.0)) * sh;
  if (mi == 8) col = base * (sunC * diff * sh * 0.6 + sky * ao * 0.5) + base * sp * 3.0 + base * float3(0.8, 0.7, 0.5) * 0.25 * pow(clamp(1.0 + dot(n, rd), 0.0, 1.0), 2.0);
  else if (mi == 9) { float fre = pow(clamp(1.0 + dot(n, rd), 0.0, 1.0), 2.0); col = mix(col, float3(0.9, 0.95, 1.0) * 1.4, fre * 0.6) + sp * float3(1.6); }
  else col += float3(1.0, 0.95, 0.85) * sp;
  return col;
}

float3 aces(float3 x) { float a = 2.51, b = 0.03, c = 2.43, d = 0.59, e = 0.14; return clamp((x * (a * x + b)) / (x * (c * x + d) + e), 0.0, 1.0); }

kernel void renderKernel(device uchar4* out [[buffer(0)]], constant Uni& U [[buffer(1)]], constant Pose& P [[buffer(2)]], uint2 gid [[thread_position_in_grid]]) {
  int W = int(U.width), Hh = int(U.height);
  int px = int(gid.x), py = int(gid.y) + int(U.tileY);
  if (px >= W || py >= Hh) return;
  float3 cpos = P.camP.xyz, tgt = P.camT.xyz;
  float focus = P.camP.w, ap = P.camT.w;
  float3 fw = normalize(tgt - cpos), rt = normalize(cross(fw, float3(0, 1, 0))), up = cross(rt, fw);
  float tanH = tan(0.2617994);
  int S = int(U.samples); int sq = int(sqrt(float(S)) + 0.5);
  float3 acc = float3(0);
  for (int s = 0; s < S; s++) {
    float jx = (float(s % sq) + 0.5) / float(sq) - 0.5, jy = (float(s / sq) + 0.5) / float(sq) - 0.5;
    float2 uv = float2((float(px) + 0.5 + jx - 0.5 * float(W)) / (0.5 * float(Hh)), -(float(py) + 0.5 + jy - 0.5 * float(Hh)) / (0.5 * float(Hh)));
    float3 rd = normalize(fw + (uv.x * rt + uv.y * up) * tanH);
    // lens
    float a1 = hash1(float(s) * 12.9898 + float(px) * 0.731 + float(py) * 1.37 + U.frame * 0.1) * 6.2831853;
    float a2 = sqrt(hash1(float(s) * 78.233 + float(px) * 1.913 + float(py) * 0.517 + U.frame * 0.3));
    float3 ro = cpos + (rt * cos(a1) + up * sin(a1)) * a2 * ap;
    float3 fp = cpos + rd * (focus / dot(rd, fw));
    rd = normalize(fp - ro);
    float t = 0.05; float2 h = float2(0); bool hit = false;
    for (int i = 0; i < 220; i++) {
      h = mapScene(ro + rd * t, P);
      if (h.x < 0.0004 * t) { hit = true; break; }
      t += h.x * 0.9;
      if (t > 12.0) break;
    }
    float3 col = float3(0.75, 0.8, 0.9);
    if (hit) col = shade(ro + rd * t, rd, h.y, P);
    // light depth haze for the far wall
    col = mix(col, float3(0.95, 0.86, 0.74) * 1.2, clamp((t - 3.0) * 0.06, 0.0, 0.25));
    acc += col;
  }
  float3 col = acc / float(S);
  col *= P.misc.w * 0.85;
  col = aces(col);
  col = pow(col, float3(1.0 / 2.2));
  // warm grade, vignette, grain
  col = col * float3(1.02, 1.0, 0.96);
  float2 q = float2(float(px) / float(W), float(py) / float(Hh));
  col *= 0.55 + 0.45 * pow(16.0 * q.x * q.y * (1.0 - q.x) * (1.0 - q.y), 0.22);
  col += (hash1(float(px) * 0.123 + float(py) * 4.567 + U.frame * 9.1) - 0.5) * 0.025;
  col = clamp(col, 0.0, 1.0);
  out[py * W + px] = uchar4(uchar3(col * 255.0), 255);
}
