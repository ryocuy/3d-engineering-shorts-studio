"""youtube_video.py - How Your Phone Streams YouTube (Phone <-> BTS <-> Google Global Cache, kit v1.1 + Local Eevee)"""
import os, sys, math

if '--' in sys.argv:
    idx = sys.argv.index('--')
    sys.argv = [sys.argv[0]] + sys.argv[idx + 1:]

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from kitjob import FPS, OFFSET, WORDS, DUR
exec(open(os.path.join(HERE, 'explainer_kit.py'), encoding='utf8').read())
exec(open(os.path.join(HERE, 'scene_extras.py'), encoding='utf8').read())

# ---------------------------------------------------------------- Cues from words.json
T_S01     = T('S01')
T_REQ     = T('S02', 'request')
T_TOWER   = T('S02', 'tower')
T_BTS     = T('S03', 'receiver')
T_LIGHT   = T('S03', 'light')
T_FIBER   = T('S04', 'underground')
T_GOOGLE  = T('S04', 'servers')
T_OCEAN   = T('S05', 'ocean')
T_LOCAL   = T('S06', 'local')
T_CACHE   = T('S06', 'cache')
T_SLICE   = T('S07', 'slices')
T_CHUNKS  = T('S07', 'chunks')
T_QUIC    = T('S08', 'quick')
T_RACE    = T('S08', 'race')
T_BEAMS   = T('S09', 'beams')
T_ANT     = T('S09', 'antenna')
T_DROP    = T('S10', 'drops')
T_SWAP    = T('S10', 'swaps')
T_STACK   = T('S11', 'stacks')
T_SUB     = T('S12', 'subscribe')
T_END     = T('S12', end=True)

# ---------------------------------------------------------------- Materials
M_req     = new_mat('req_cyan', (0.10, 0.90, 1.00), rough=0.2, emit=2.8)
M_ret     = new_mat('ret_yt_red', (1.00, 0.14, 0.12), rough=0.2, emit=2.8)
M_low     = new_mat('abr_amber', (1.00, 0.72, 0.10), rough=0.2, emit=2.6)
M_dark    = new_mat('dark_metal', (0.06, 0.08, 0.11), rough=0.35, spec=0.6)
M_rack    = new_mat('server_rack', (0.08, 0.10, 0.14), rough=0.30, spec=0.7)
M_led_g   = new_mat('led_green', (0.10, 0.95, 0.45), rough=0.2, emit=3.2)
M_led_b   = new_mat('led_blue', (0.12, 0.75, 1.00), rough=0.2, emit=3.0)
M_bldg    = new_mat('dc_wall', (0.82, 0.84, 0.88), rough=0.85)
M_dc_flr  = new_mat('dc_floor', (0.24, 0.27, 0.32), rough=0.55)
M_phone   = new_mat('phone_scr', (0.12, 0.14, 0.18), rough=0.15, emit=1.4)
M_yt_play = new_mat('yt_play', (1.00, 0.12, 0.10), rough=0.2, emit=2.6)

# ---------------------------------------------------------------- Ground, Lawn & Set Dressing
box('ENV_soil', -45, 45, 0.0, 90.0, -18.0, 0.0, M_soil)
box('ENV_lawn', -45, 45, 0.0, 35.0, 0.0, 0.03, M_grass)
tree(-7.4, 2.8, h=3.8, r=1.4)
tree(7.8, 3.0, h=4.2, r=1.6)

# ---------------------------------------------------------------- Zone 1 (Left): Mascot & Smartphone
char_root, arm_l, arm_r = make_char('CHAR_viewer', (-5.3, 0.75, 0.03), helmet=False)
arm(arm_r, 0.0, -78)
arm(arm_l, 0.0, 15)
phone_body = box('PHONE_body', -5.12, -4.86, 0.38, 0.46, 1.05, 1.52, M_dark)
phone_scr  = box('PHONE_scr',  -5.10, -4.88, 0.36, 0.385, 1.09, 1.48, M_phone)
yt_badge   = box('PHONE_yt',   -5.05, -4.93, 0.35, 0.365, 1.22, 1.35, M_yt_play)
pulse(yt_badge, T_STACK, T_END, period=0.45, amp=0.14, ip='BEZIER')

# ---------------------------------------------------------------- Zone 2 (Mid-Left): BTS Cell Tower + Open Cutaway Base Cabinet
# Lattice Mast (4 vertical legs + cross bars)
for lx in (-2.55, -2.25):
    for ly in (0.45, 0.75):
        cyl(f'BTS_leg_{lx}_{ly}', (lx, ly, 1.3), 0.035, 4.0, M_steel, seg=8)
for bz in (1.9, 2.7, 3.5, 4.3, 5.0):
    box(f'BTS_brace_{bz}', -2.58, -2.22, 0.42, 0.78, bz, bz + 0.06, M_steel)

# Top 5G/4G Sector Antennas (3 white panels)
for ax, ay in [(-2.62, 0.55), (-2.40, 0.42), (-2.18, 0.55)]:
    box(f'BTS_ant_{ax}', ax - 0.08, ax + 0.08, ay - 0.06, ay + 0.06, 4.65, 5.35, M_white)

# Open Cutaway BTS Equipment Cabinet at base of tower (x = -2.85 .. -1.95, y = 0 .. 1.0, z = 0.03 .. 1.35)
box('BTS_cab_floor', -2.85, -1.95, 0.0, 1.0, 0.03, 0.10, M_conc)
box('BTS_cab_left',  -2.85, -2.78, 0.0, 1.0, 0.10, 1.35, M_conc)
box('BTS_cab_right', -2.02, -1.95, 0.0, 1.0, 0.10, 1.35, M_conc)
box('BTS_cab_back',  -2.78, -2.02, 0.92, 1.0, 0.10, 1.35, M_conc)
box('BTS_cab_top',   -2.88, -1.92, 0.0, 1.04, 1.35, 1.44, M_conc)
# Inside BTS Cabinet: Baseband / Optical Transceiver Rack
box('BTS_unit', -2.68, -2.12, 0.20, 0.80, 0.15, 1.15, M_rack)
box('BTS_led1', -2.60, -2.20, 0.18, 0.21, 0.85, 0.92, M_led_b)
box('BTS_led2', -2.60, -2.20, 0.18, 0.21, 0.55, 0.62, M_led_g)

# ---------------------------------------------------------------- Zone 3 (Right): Local Google Global Cache (GGC) Cutaway Building
# Open Cutaway Carrier / GGC Data Center (x = 2.0 .. 5.8, z = 0.03 .. 3.4)
box('DC_slab',  1.9, 5.9, 0.0, 3.2, 0.03, 0.18, M_dc_flr)
box('DC_left',  2.0, 2.15, 0.0, 3.2, 0.18, 3.3, M_bldg)
box('DC_right', 5.65, 5.8, 0.0, 3.2, 0.18, 3.3, M_bldg)
box('DC_back',  2.15, 5.65, 3.05, 3.2, 0.18, 3.3, M_bldg)
box('DC_roof',  1.8, 6.0, 0.0, 3.3, 3.3, 3.55, M_conc)

# 3 Server Racks inside Google Global Cache Building
for r_i, rx in enumerate((2.75, 3.90, 5.05)):
    box(f'GGC_rack_{r_i}', rx - 0.42, rx + 0.42, 0.55, 1.45, 0.18, 2.75, M_rack)
    for l_i in range(5):
        lz = 0.50 + l_i * 0.42
        box(f'GGC_led_{r_i}_{l_i}', rx - 0.30, rx + 0.30, 0.52, 0.55, lz, lz + 0.06,
            M_led_b if (l_i + r_i) % 2 == 0 else M_led_g)

# ---------------------------------------------------------------- Underground Fiber Conduit (BTS <-> Google Cache)
FIBER_REQ = [(-2.40, 0.0, 0.45), (-2.40, 0.0, -1.25), (2.75, 0.0, -1.25), (2.75, 0.0, 0.45)]
FIBER_RET = list(reversed(FIBER_REQ))
fiber_pipe = pipe('PIPE_fiber_backbone', FIBER_REQ, R=0.095)
extend(fiber_pipe, T_FIBER - 0.3, T_FIBER + 0.5)

# Request Flow (Phone -> BTS -> Underground Fiber -> Google Cache)
RF_REQ_PTS = [(-4.95, 0.25, 1.38), (-3.7, 0.35, 3.2), (-2.40, 0.40, 4.95)]
req_rf_wave = tube('WAVE_req_rf', [
    (-4.95 + (k / 24.0) * 2.55, 0.25, 1.38 + (k / 24.0) * 3.55 + math.sin((k / 24.0) * math.pi * 6) * 0.15)
    for k in range(25)
], 0.032, M_req)
extend([req_rf_wave], T_REQ, T_TOWER + 0.3)
vanish(req_rf_wave, T_QUIC - 0.2, dur=0.25)

flow('FLOW_req_rf', front(RF_REQ_PTS, y=0.18), T_REQ, T_QUIC, speed=3.8, gap=0.7, r=0.06, m=M_req)
flow('FLOW_req_tower', [(-2.40, 0.35, 4.95), (-2.40, 0.35, 0.45)], T_BTS, T_QUIC, speed=4.0, gap=0.7, r=0.055, m=M_req)
flow('FLOW_req_fiber', front(FIBER_REQ, y=-0.09), T_LIGHT, T_SLICE, speed=5.2, gap=0.85, r=0.065, m=M_req)

# ---------------------------------------------------------------- DASH Video Chunks Slicing at Google Cache (S07)
chunk_objs = []
for c_i in range(4):
    cx = 2.75 + (c_i % 2) * 0.35
    cz = 1.95 - (c_i // 2) * 0.35
    ch = box(f'DASH_chunk_{c_i}', cx - 0.13, cx + 0.13, 0.15, 0.41, cz - 0.13, cz + 0.13, M_ret)
    pop(ch, T_SLICE + c_i * 0.16, dur=0.20)
    travel(ch, [(T_CHUNKS + c_i * 0.12, (0.0, 0.0, 0.0)), (T_QUIC + 0.4 + c_i * 0.12, (0.0, 0.0, -1.2))])
    vanish(ch, T_QUIC + 0.5 + c_i * 0.12, dur=0.18)
    chunk_objs.append(ch)

# ---------------------------------------------------------------- Return Flow (Google Cache -> Fiber -> BTS -> Phone!)
flow('FLOW_ret_fiber', front(FIBER_RET, y=-0.10), T_QUIC, T_END, speed=5.8, gap=0.8, r=0.072, m=M_ret)
flow('FLOW_ret_tower', [(-2.40, 0.35, 0.45), (-2.40, 0.35, 4.95)], T_RACE, T_END, speed=4.4, gap=0.7, r=0.06, m=M_ret)

RF_RET_PTS = [(-2.40, 0.40, 4.95), (-3.7, 0.35, 3.2), (-4.95, 0.25, 1.38)]
ret_rf_wave = tube('WAVE_ret_rf', [
    (-2.40 - (k / 28.0) * 2.55, 0.22, 4.95 - (k / 28.0) * 3.55 + math.sin((k / 28.0) * math.pi * 8) * 0.18)
    for k in range(29)
], 0.036, M_ret)
extend([ret_rf_wave], T_BEAMS, T_ANT + 0.5)
flow('FLOW_ret_rf', front(RF_RET_PTS, y=0.16), T_BEAMS, T_END, speed=4.5, gap=0.65, r=0.068, m=M_ret)

# Adaptive Bitrate Smaller Chunk Indicator when Signal Drops (S10)
abr_chunk = box('ABR_small_chunk', -3.85, -3.55, 0.10, 0.40, 2.85, 3.15, M_low)
pop(abr_chunk, T_DROP, dur=0.22)
pulse(abr_chunk, T_SWAP, T_STACK - 0.2, period=0.35, amp=0.15, ip='BEZIER')
vanish(abr_chunk, T_STACK, dur=0.20)

# Mascot celebrates when YouTube video plays smoothly!
raise_arms((arm_l, arm_r), T_STACK, T_END - 0.4, deg=145)

# ---------------------------------------------------------------- 3D Billboard Tags (timed to spoken words)
for nm, txt, tx, tz, t_in, t_out in [
    ('TAG_phone',  'PHONE REQUEST\n(QUIC)',       -5.0, 2.35, T_REQ,    T_BTS),
    ('TAG_bts',    'BTS CELL TOWER\nRF -> LIGHT', -2.4, 5.95, T_TOWER,  T_FIBER),
    ('TAG_fiber',  'UNDERGROUND\nFIBER OPTIC',     0.2, -0.55, T_FIBER, T_LOCAL),
    ('TAG_ggc',    'GOOGLE GLOBAL\nCACHE (ISP)',   3.9, 3.95, T_LOCAL,  T_SLICE),
    ('TAG_dash',   'DASH CHUNKS\n2-4 SECONDS',     3.5, 3.85, T_SLICE,  T_QUIC),
    ('TAG_ret',    'QUIC STREAM\nRETURN PATH',     0.2, 1.35, T_QUIC,   T_BEAMS),
    ('TAG_beam',   'BEAMED TO\nPHONE ANTENNA',    -3.7, 4.15, T_BEAMS,  T_DROP),
    ('TAG_abr',    'ADAPTIVE\nBITRATE',           -3.7, 3.75, T_DROP,   T_STACK),
    ('TAG_play',   'INSTANT\nPLAYBACK!',          -5.0, 2.55, T_STACK,  T_END),
]:
    tg = label(nm, txt, x=tx, z=tz, size=0.24, y=-0.20, billboard=True)
    pop(tg, t_in, dur=0.24)
    vanish(tg, t_out, dur=0.20)

# ---------------------------------------------------------------- Camera Choreography
P_WIDE   = pose(-0.2, 14.5, 2.4, 1.6)
P_PHONE  = pose(-4.2, 6.8, 1.9, 1.5)
P_BTS    = pose(-2.6, 8.8, 3.2, 2.6)
P_FIBER  = pose(0.2, 9.2, 0.2, -0.4)
P_GGC    = pose(3.8, 8.6, 2.2, 1.7)
P_RET    = pose(0.2, 10.5, 1.6, 0.8)
P_BEAM   = pose(-3.6, 8.2, 3.2, 2.8)
P_PLAY   = pose(-4.6, 6.5, 1.8, 1.4)

shot(0.0,     T_REQ,    P_WIDE,  push(P_WIDE, 0.05), mv=0.0, cut=True)
shot(T_REQ,   T_BTS,    P_PHONE, push(P_PHONE, 0.06, dx=0.8), mv=1.0)
shot(T_BTS,   T_FIBER,  P_BTS,   push(P_BTS, 0.05), mv=1.1)
shot(T_FIBER, T_LOCAL,  P_FIBER, push(P_FIBER, 0.04, dx=0.8), mv=1.1)
shot(T_LOCAL, T_QUIC,   P_GGC,   push(P_GGC, 0.06), mv=1.1)
shot(T_QUIC,  T_BEAMS,  P_RET,   push(P_RET, 0.05, dx=-0.8), mv=1.0)
shot(T_BEAMS, T_STACK,  P_BEAM,  push(P_BEAM, 0.05), mv=1.0)
shot(T_STACK, T_SUB,    P_PLAY,  push(P_PLAY, 0.06), mv=1.0)
shot(T_SUB,   DUR,      P_WIDE,  push(P_WIDE, 0.04), mv=1.2)

# ---------------------------------------------------------------- Local Fast Eevee Renderer
def render_local_eevee():
    import time
    if MODE == 'none':
        print(f'scene built (none): {len(bpy.data.objects)} objects, {LAST} frames', flush=True)
        return
    for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
        try:
            sc.render.engine = eng
            break
        except Exception:
            continue
    if hasattr(sc, 'eevee'):
        if hasattr(sc.eevee, 'taa_render_samples'):
            sc.eevee.taa_render_samples = SPP
        if hasattr(sc.eevee, 'use_raytracing'):
            sc.eevee.use_raytracing = False
    sc.render.resolution_x = RX
    sc.render.resolution_y = RY
    sc.render.resolution_percentage = 100
    try:
        sc.view_settings.view_transform = 'Standard'
        sc.view_settings.look = 'None'
    except Exception:
        pass
    FMT = os.environ.get('KIT_FMT', 'JPEG')
    EXT = 'jpg' if FMT == 'JPEG' else 'png'
    sc.render.image_settings.file_format = FMT
    if FMT == 'JPEG':
        sc.render.image_settings.quality = 95
    print(f'scene built (EEVEE): {len(bpy.data.objects)} objects, {LAST} frames, spp={SPP}', flush=True)
    t_all = time.time()
    if MODE == 'still':
        os.makedirs(OUT, exist_ok=True)
        for ts in REST:
            t = float(ts); f = fr(t); fi = int(f); tf = time.time()
            sc.frame_set(fi, subframe=f - fi)
            sc.render.filepath = os.path.join(OUT, f't_{int(round(t * 100)):05d}.{EXT}')
            bpy.ops.render.render(write_still=True)
            print(f'STILL t={t:.2f}s {time.time() - tf:.2f}s', flush=True)
    elif MODE == 'anim':
        os.makedirs(OUT, exist_ok=True)
        f0, f1 = int(REST[0]), int(REST[1]); step = int(REST[2]) if len(REST) > 2 else 1; n = 0
        for f in range(f0, f1 + 1, step):
            path = os.path.join(OUT, f'f_{f:05d}.{EXT}')
            if os.path.exists(path) and os.path.getsize(path) > 1000:
                continue
            tf = time.time(); sc.frame_set(f); sc.render.filepath = path
            bpy.ops.render.render(write_still=True); n += 1
            if n % 30 == 1:
                print(f'FRAME {f}/{f1} {time.time() - tf:.2f}s', flush=True)
        print(f'ANIM {f0}-{f1}: {n} frames in {time.time() - t_all:.1f}s', flush=True)

render_local_eevee()
