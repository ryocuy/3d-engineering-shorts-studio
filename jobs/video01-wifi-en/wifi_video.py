"""wifi_video.py - How Wi-Fi Actually Works (3D Engineering Cutaway, kit v1.1 + Local Eevee M1)"""
import os, sys, math

# Strip Blender CLI args before '--' so explainer_kit sees [script, MODE, RX, RY, SPP, OUT, ...]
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
T_UNDER   = T('S02', 'underneath')
T_FIBER   = T('S03', 'fiber')
T_LIGHT   = T('S03', 'light')
T_ROUTER  = T('S04', 'router')
T_RADIO   = T('S04', 'radio')
T_BITS    = T('S05', 'billions')
T_SHAPES  = T('S06', 'shapes')
T_BLAST   = T('S07', 'blast')
T_WALL    = T('S08', 'concrete')
T_BANDS   = T('S09', 'bands')
T_5GHZ    = T('S10', 'Five')
T_SHORT   = T('S10', 'shorter')
T_LOSE    = T('S11', 'lose')
T_24GHZ   = T('S12', 'Two')
T_BEND    = T('S12', 'bend')
T_PHONE   = T('S13', 'phone')
T_DECODE  = T('S13', 'decodes')
T_MOVE    = T('S14', 'moving')
T_DOUBLE  = T('S14', 'doubles')
T_SUB     = T('S15', 'subscribe')
T_END     = T('S15', end=True)

# ---------------------------------------------------------------- Custom Materials
M_fiber   = new_mat('fiber_glow', (0.10, 0.90, 1.00), rough=0.2, emit=3.0)
M_router  = new_mat('router_body', (0.06, 0.08, 0.11), rough=0.32, spec=0.6)
M_led     = new_mat('router_led', (0.10, 0.95, 0.55), rough=0.2, emit=3.5)
M_5g      = new_mat('wave_5ghz', (0.12, 0.78, 1.00), rough=0.25, emit=2.6)
M_5g_dead = new_mat('wave_5ghz_dead', (1.00, 0.25, 0.12), rough=0.3, emit=2.4)
M_24g     = new_mat('wave_24ghz', (0.15, 0.92, 0.48), rough=0.25, emit=2.4)
M_bit1    = new_mat('bit_one', (0.10, 0.88, 1.00), rough=0.2, emit=2.8)
M_bit0    = new_mat('bit_zero', (1.00, 0.75, 0.10), rough=0.2, emit=2.4)
M_wall_in = new_mat('inner_wall', (0.86, 0.84, 0.80), rough=0.85)
M_floor   = new_mat('wood_floor', (0.48, 0.34, 0.22), rough=0.65)
M_roof    = new_mat('house_roof', (0.22, 0.26, 0.32), rough=0.6)
M_sofa    = new_mat('sofa_blue', (0.18, 0.32, 0.52), rough=0.88)
M_bed     = new_mat('bed_cloth', (0.78, 0.82, 0.88), rough=0.9)
M_phone   = new_mat('phone_screen', (0.15, 0.75, 1.00), rough=0.15, emit=2.2)

# ---------------------------------------------------------------- Set: Cutaway House (y = 0 cut face, z = 0 ground)
# Ground soil cross-section & green lawn
box('ENV_soil', -40, 40, 0.0, 80.0, -18.0, 0.0, M_soil)
box('ENV_lawn', -40, 40, 0.0, 30.0, 0.0, 0.03, M_grass)
tree(-6.2, 2.5, h=3.6, r=1.4)
tree(6.8, 3.2, h=4.0, r=1.6)

# House Cutaway Structure (x = -4.2 to +4.2, z = 0.03 to 3.4)
# Living Room (left: -4.2 .. +0.1) | Thick Concrete Wall (x = 0.1 .. 0.55) | Bedroom (right: +0.55 .. +4.2)
box('HOUSE_slab', -4.4, 4.4, 0.0, 3.4, 0.0, 0.18, M_conc)
box('HOUSE_floor', -4.1, 4.1, 0.01, 3.2, 0.18, 0.23, M_floor)
box('HOUSE_back', -4.2, 4.2, 3.1, 3.4, 0.18, 3.3, M_wall_in)
box('HOUSE_left', -4.2, -3.95, 0.0, 3.4, 0.18, 3.3, M_conc)
box('HOUSE_right', 3.95, 4.2, 0.0, 3.4, 0.18, 3.3, M_conc)
# Pitched roof prism
prism('HOUSE_roof', [(-4.6, 3.25), (0.0, 4.75), (4.6, 3.25), (4.6, 3.50), (0.0, 5.02), (-4.6, 3.50)], 0.0, 3.6, M_roof)

# Thick Concrete Interior Wall (star obstacle for 5 GHz vs 2.4 GHz!)
wall_mid = box('WALL_concrete', 0.05, 0.50, 0.0, 3.15, 0.23, 3.25, M_conc)

# Living Room Furniture (Table + Router)
box('FURN_table_top', -3.3, -2.1, 0.35, 1.45, 0.88, 0.96, M_wood)
box('FURN_table_l1', -3.22, -3.12, 0.42, 0.52, 0.23, 0.88, M_wood)
box('FURN_table_l2', -2.28, -2.18, 0.42, 0.52, 0.23, 0.88, M_wood)

# Wi-Fi Router (moves from low shelf to high shelf at S14!)
router_root = empty('ROUTER_root', (-2.70, 0.65, 0.96))
box('ROUTER_body', -0.35, 0.35, -0.22, 0.22, 0.0, 0.14, M_router, parent=router_root)
box('ROUTER_led', -0.22, 0.22, -0.23, -0.21, 0.05, 0.08, M_led, parent=router_root)
cyl('ROUTER_ant1', (-0.24, 0.12, 0.12), 0.022, 0.55, M_router, parent=router_root)
cyl('ROUTER_ant2', (0.00, 0.12, 0.12), 0.022, 0.58, M_router, parent=router_root)
cyl('ROUTER_ant3', (0.24, 0.12, 0.12), 0.022, 0.55, M_router, parent=router_root)

# Bedroom Furniture + Mascot standing cleanly on wood floor beside bed (right room)
box('FURN_bed_base', 2.25, 3.85, 0.8, 2.5, 0.23, 0.58, M_wood)
box('FURN_bed_mat', 2.30, 3.80, 0.85, 2.45, 0.58, 0.78, M_bed)
char_root, arm_l, arm_r = make_char('CHAR_user', (1.45, 0.85, 0.23), helmet=False)
arm(arm_r, 0.0, -75)
arm(arm_l, 0.0, 15)
# Smartphone in mascot's hand
phone = box('PHONE_device', 1.62, 1.84, 0.48, 0.55, 1.18, 1.56, M_router)
phone_scr = box('PHONE_screen', 1.64, 1.82, 0.46, 0.485, 1.21, 1.53, M_phone)
pulse(phone_scr, T_PHONE, T_DECODE + 1.5, period=0.45, amp=0.12, ip='BEZIER')

# ---------------------------------------------------------------- Underground Fiber Cable + Light Pulses
FIBER_PTS = [(-9.5, 0.0, -1.35), (-3.0, 0.0, -1.35), (-2.70, 0.0, -1.35), (-2.70, 0.0, 0.98)]
fiber_pipe = pipe('PIPE_fiber', FIBER_PTS, R=0.085)
extend(fiber_pipe, T_FIBER - 0.3, T_FIBER + 0.5)
flow('FLOW_light', front(FIBER_PTS), T_LIGHT - 0.1, T_END, speed=3.4, gap=0.65, r=0.055, m=M_fiber)

# ---------------------------------------------------------------- Binary Bits (1s and 0s emerging from router)
bits_objs = []
for b_i in range(10):
    bx = -2.45 + b_i * 0.22
    bz = 1.65 + (b_i % 2) * 0.28
    is_one = (b_i % 2 == 0)
    bo = text(f'BIT_{b_i}', '1' if is_one else '0', (bx, -0.05, bz), 0.26, M_bit1 if is_one else M_bit0)
    t_show = T_BITS + b_i * 0.12
    pop(bo, t_show, dur=0.18)
    vanish(bo, T_BLAST - 0.1, dur=0.18)
    bits_objs.append(bo)

# ---------------------------------------------------------------- 5 GHz Short Fast Waves (slams into Concrete Wall!)
waves_5g = []
for w_i in range(4):
    pts_5g = []
    for k in range(36):
        u = k / 35.0
        wx = -2.45 + u * 2.48  # stops right at Concrete Wall x = 0.03!
        wz = 1.60 + math.sin(u * math.pi * 10.0 + w_i * 0.6) * 0.16 + (w_i - 1.5) * 0.18
        pts_5g.append((wx, -0.04, wz))
    w_obj = tube(f'WAVE_5G_{w_i}', pts_5g, 0.028, M_5g)
    extend([w_obj], T_RADIO + w_i * 0.12, T_RADIO + 0.9 + w_i * 0.12)
    vanish(w_obj, T_24GHZ - 0.2, dur=0.22)
    waves_5g.append(w_obj)

# Red blocked impact marker on concrete wall when 5 GHz loses energy!
wall_hit = box('WALL_hit_glow', -0.02, 0.06, -0.06, 0.15, 1.05, 2.25, M_5g_dead)
pop(wall_hit, T_LOSE, dur=0.25)
pulse(wall_hit, T_LOSE + 0.3, T_24GHZ - 0.3, period=0.4, amp=0.10, ip='BEZIER')
vanish(wall_hit, T_24GHZ - 0.15, dur=0.2)

# ---------------------------------------------------------------- 2.4 GHz Long Waves (penetrates wall to Phone!)
waves_24g = []
for w_i in range(3):
    pts_24 = []
    for k in range(44):
        u = k / 43.0
        wx = -2.45 + u * 4.95  # passes straight through x=0.05..0.50 concrete wall to phone at x=2.5!
        wz = 1.55 + math.sin(u * math.pi * 4.0 + w_i * 0.8) * 0.28 + (w_i - 1.0) * 0.22
        pts_24.append((wx, -0.05, wz))
    w_obj = tube(f'WAVE_24G_{w_i}', pts_24, 0.034, M_24g)
    extend([w_obj], T_24GHZ + w_i * 0.15, T_BEND + 0.8 + w_i * 0.15)
    waves_24g.append(w_obj)

# Signal dots travelling from router straight into phone antenna
SIG_PATH = [(-2.45, -0.06, 1.55), (-0.8, -0.06, 1.75), (0.3, -0.06, 1.50), (1.4, -0.06, 1.65), (2.52, -0.06, 1.42)]
flow('FLOW_wifi_24g', SIG_PATH, T_BEND, T_END, speed=3.6, gap=0.75, r=0.055, m=M_24g)

# Router Moves Higher at S14 ("moving your router off the floor")!
key(router_root, 'location', 0.0, (-2.70, 0.65, 0.96), ip='CONSTANT')
key(router_root, 'location', T_MOVE - 0.1, (-2.70, 0.65, 0.96), ip='SINE', ease='EASE_IN_OUT')
key(router_root, 'location', T_DOUBLE + 0.2, (-2.15, 0.65, 2.25), ip='SINE', ease='EASE_IN_OUT')

# High Wall Shelf appearing under elevated router
shelf = box('FURN_high_shelf', -2.65, -1.65, 0.35, 1.05, 2.18, 2.25, M_wood)
pop(shelf, T_MOVE, dur=0.25)

# Mascot celebrates when speed doubles!
raise_arms((arm_l, arm_r), T_DOUBLE, T_END - 0.5, deg=145)

# ---------------------------------------------------------------- 3D Billboard Tags (timed to spoken words!)
for nm, txt, tx, tz, t_in, t_out in [
    ('TAG_fiber', 'FIBER OPTIC\nLIGHT PULSES', -5.2, -0.65, T_FIBER, T_ROUTER),
    ('TAG_router', 'WI-FI ROUTER', -2.7, 2.25, T_ROUTER, T_WALL),
    ('TAG_wall', 'CONCRETE WALL', 0.28, 3.65, T_WALL, T_24GHZ),
    ('TAG_5g', '5 GHz: FAST\nSHORT WAVES', -1.2, 2.55, T_5GHZ, T_24GHZ - 0.15),
    ('TAG_24g', '2.4 GHz: LONG\nPASSES WALLS', 0.25, 2.55, T_24GHZ, T_PHONE - 0.25),
    ('TAG_phone', 'PHONE ANTENNA\nDECODES BITS', 1.65, 2.40, T_PHONE, T_MOVE - 0.15),
    ('TAG_tip', 'ELEVATE ROUTER\n2X SPEED!', -2.15, 3.15, T_DOUBLE, T_END),
]:
    tg = label(nm, txt, x=tx, z=tz, size=0.22, y=-0.16, billboard=True)
    pop(tg, t_in, dur=0.25)
    vanish(tg, t_out, dur=0.20)

# ---------------------------------------------------------------- Camera Choreography (pose(x, dist, cam_z, target_z))
# Frame height = dist; keep house subject in 15%-60% of frame height so captions at 67-70% stay clear!
P_WIDE   = pose(0.0, 12.2, 1.9, 1.3)
P_UNDER  = pose(-3.6, 8.2, 0.3, -0.3)
P_ROUTER = pose(-2.3, 6.2, 1.8, 1.5)
P_BITS   = pose(-1.4, 5.4, 1.9, 1.65)
P_WALL   = pose(-0.4, 6.8, 2.0, 1.7)
P_24G    = pose(0.5, 9.2, 2.0, 1.6)
P_PHONE  = pose(1.65, 5.8, 1.7, 1.4)
P_TIP    = pose(-1.0, 9.5, 2.1, 1.8)

shot(0.0,     T_UNDER,  P_WIDE,   push(P_WIDE, 0.05), mv=0.0, cut=True)
shot(T_UNDER, T_ROUTER, P_UNDER,  push(P_UNDER, 0.05), mv=1.1)
shot(T_ROUTER,T_BITS,   P_ROUTER, push(P_ROUTER, 0.06), mv=1.1)
shot(T_BITS,  T_WALL,   P_BITS,   push(P_BITS, 0.04, dx=0.5), mv=0.9)
shot(T_WALL,  T_24GHZ,  P_WALL,   push(P_WALL, 0.05), mv=1.0)
shot(T_24GHZ, T_PHONE,  P_24G,    push(P_24G, 0.04, dx=0.4), mv=1.1)
shot(T_PHONE, T_MOVE,   P_PHONE,  push(P_PHONE, 0.05), mv=1.0)
shot(T_MOVE,  T_SUB,    P_TIP,    push(P_TIP, 0.05), mv=1.1)
shot(T_SUB,   DUR,      P_WIDE,   push(P_WIDE, 0.04), mv=1.2)

# ---------------------------------------------------------------- Local Fast Eevee Renderer (Mac M1 Free Edition)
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
    elif MODE == 'blend':
        bpy.ops.wm.save_as_mainfile(filepath=OUT)
        print('saved', OUT)

render_local_eevee()
