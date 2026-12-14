"""crash_video.py - How iPhone 14 Crash Detection Saved Two Lives (911 + Satellite SOS, kit v1.1 + Local Eevee)"""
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
T_CLIFF   = T('S01', 'cliff')
T_ZERO    = T('S02', 'zero')
T_INSIDE  = T('S03', 'inside')
T_ROCKS   = T('S03', 'rocks')
T_ACCEL   = T('S04', 'accelerometer')
T_256G    = T('S04', 'fifty')
T_GYRO    = T('S05', 'gyroscope')
T_FLIP    = T('S05', 'flipping')
T_BARO    = T('S06', 'barometer')
T_AIRBAG  = T('S06', 'airbags')
T_MIC     = T('S07', 'microphone')
T_FOUR    = T('S08', 'Four')
T_TWENTY  = T('S08', 'twenty')
T_911     = T('S09', 'nine')
T_SAT     = T('S10', 'satellite')
T_HELI    = T('S11', 'helicopter')
T_ALIVE   = T('S11', 'alive')
T_SUB     = T('S12', 'subscribe')
T_END     = T('S12', end=True)

# ---------------------------------------------------------------- Dusk/Night Canyon Mood + Materials
sun_d.energy = 2.2
key(sun_d, 'color', 0.0, (0.45, 0.58, 0.85), ip='CONSTANT')
M_car_red = new_mat('car_red', (0.85, 0.10, 0.10), rough=0.25, spec=0.8)
M_tire    = new_mat('car_tire', (0.04, 0.04, 0.05), rough=0.85)
M_glass   = new_mat('car_glass', (0.18, 0.35, 0.48), rough=0.1, spec=0.9, alpha=0.7)
M_rock    = new_mat('canyon_rock', (0.28, 0.22, 0.18), rough=0.92)
M_road    = new_mat('asphalt', (0.09, 0.10, 0.12), rough=0.88)
M_chassis = new_mat('iphone_body', (0.07, 0.08, 0.11), rough=0.28, spec=0.7)
M_pcb     = new_mat('iphone_pcb', (0.02, 0.06, 0.04), rough=0.35, spec=0.5)
M_s_acc   = new_mat('sens_accel', (0.10, 0.88, 1.00), rough=0.2, emit=2.8)
M_s_gyr   = new_mat('sens_gyro',  (0.65, 0.25, 1.00), rough=0.2, emit=2.8)
M_s_bar   = new_mat('sens_baro',  (0.15, 0.92, 0.48), rough=0.2, emit=2.8)
M_s_mic   = new_mat('sens_mic',   (1.00, 0.68, 0.10), rough=0.2, emit=2.8)
M_sos     = new_mat('sos_red',    (1.00, 0.10, 0.08), rough=0.2, emit=3.4)
M_sat_g   = new_mat('sat_gold',   (0.92, 0.68, 0.14), rough=0.2, spec=0.9)
M_sat_b   = new_mat('sat_solar',  (0.08, 0.25, 0.72), rough=0.25, spec=0.8)
M_heli    = new_mat('heli_white', (0.92, 0.94, 0.96), rough=0.35, spec=0.6)

# ---------------------------------------------------------------- Zone A (Left): Canyon Cliff + Crashed Car + Airbag
box('ENV_soil', -45, 45, 0.0, 90.0, -18.0, 0.0, M_soil)
box('ENV_canyon_floor', -45, 45, 0.0, 35.0, 0.0, 0.04, M_rock)
# Steep Cliff & Highway Road on far left (x = -12 .. -5.2, z = 4.2)
prism('ENV_cliff', [(-14.0, 0.0), (-14.0, 4.2), (-6.8, 4.2), (-4.5, 0.0)], 0.0, 5.5, M_rock)
box('ENV_road', -14.0, -6.7, 0.2, 4.5, 4.20, 4.32, M_road)
# Rocky boulders at canyon bottom
for idx, (rx, rz, rr) in enumerate([(-3.8, 0.25, 0.42), (-1.1, 0.30, 0.48), (-0.4, 0.20, 0.35)]):
    sphere(f'ENV_rock_{idx}', (rx, 0.9, rz), rr, M_rock, sx=1.3, sy=1.1, sz=0.75, seg=8)

# Car that plunges off cliff (S01) and flips at bottom (S02 -> S03)
car_root = empty('CAR_root', (-8.5, 1.2, 4.65))
box('CAR_body', -1.0, 1.0, -0.5, 0.5, -0.25, 0.22, M_car_red, parent=car_root)
box('CAR_cabin', -0.55, 0.45, -0.45, 0.45, 0.22, 0.58, M_glass, parent=car_root)
for wx, wy in [(-0.65, -0.52), (0.65, -0.52), (-0.65, 0.52), (0.65, 0.52)]:
    cyl(f'CAR_wheel_{wx}_{wy}', (wx, wy, -0.25), 0.24, 0.14, M_tire, seg=12, parent=car_root)
# Airbag inside car cabin (pops open at S06!)
airbag = sphere('CAR_airbag', (-0.15, 0.0, 0.35), 0.36, M_white, sx=1.1, sy=0.9, sz=0.9, seg=12, parent=car_root)
pop(airbag, T_AIRBAG, dur=0.18)

# Animate Car Crash trajectory: highway -> plunge -> flip upside down at (-2.3, 1.2, 0.58)!
key(car_root, 'location', 0.0, (-8.5, 1.2, 4.65), ip='LINEAR')
key(car_root, 'rotation_euler', 0.0, (0.0, 0.0, 0.0), ip='LINEAR')
key(car_root, 'location', T_CLIFF, (-6.2, 1.2, 4.45), ip='SINE', ease='EASE_IN')
key(car_root, 'rotation_euler', T_CLIFF, (0.0, math.radians(18), 0.0), ip='SINE')
key(car_root, 'location', T_ZERO - 0.3, (-2.3, 1.2, 0.58), ip='SINE', ease='EASE_OUT')
key(car_root, 'rotation_euler', T_ZERO - 0.3, (0.0, math.radians(172), 0.0), ip='SINE', ease='EASE_OUT')

# ---------------------------------------------------------------- Zone B (Right x = +6.5): Giant Cutaway iPhone 14 + 4 Sensors
# Open Cutaway iPhone Shell facing camera (x = 4.9 .. 8.1, z = 0.2 .. 4.4)
box('IPHONE_back',  4.9, 8.1, 0.55, 0.85, 0.20, 4.40, M_chassis)
box('IPHONE_left',  4.9, 5.05, 0.0, 0.55, 0.20, 4.40, M_chassis)
box('IPHONE_right', 7.95, 8.1, 0.0, 0.55, 0.20, 4.40, M_chassis)
box('IPHONE_bot',   5.05, 7.95, 0.0, 0.55, 0.20, 0.35, M_chassis)
box('IPHONE_top',   5.05, 7.95, 0.0, 0.55, 4.25, 4.40, M_chassis)
box('IPHONE_pcb',   5.25, 7.75, 0.35, 0.52, 0.55, 4.05, M_pcb)

# 4 Sensor Modules inside iPhone Cutaway
sens_acc  = box('SENS_accel', 5.45, 6.35, 0.15, 0.35, 2.85, 3.65, M_s_acc)
sens_gyr  = box('SENS_gyro',  6.65, 7.55, 0.15, 0.35, 2.85, 3.65, M_s_gyr)
sens_bar  = box('SENS_baro',  5.45, 6.35, 0.15, 0.35, 1.45, 2.25, M_s_bar)
sens_mic  = box('SENS_mic',   6.65, 7.55, 0.15, 0.35, 1.45, 2.25, M_s_mic)

pulse(sens_acc, T_ACCEL, T_GYRO, period=0.35, amp=0.18, ip='BEZIER')
# Spin Gyroscope rapidly when named!
key(sens_gyr, 'rotation_euler', T_GYRO, (0.0, 0.0, 0.0), ip='LINEAR')
key(sens_gyr, 'rotation_euler', T_BARO, (0.0, math.radians(720), 0.0), ip='LINEAR')
pulse(sens_bar, T_BARO, T_MIC, period=0.35, amp=0.18, ip='BEZIER')
pulse(sens_mic, T_MIC, T_FOUR, period=0.35, amp=0.18, ip='BEZIER')

# SOS Emergency 911 Beacon Panel above/on iPhone (triggers at T_FOUR -> T_END)
sos_box = box('IPHONE_sos_panel', 5.35, 7.65, 0.08, 0.32, 0.60, 1.15, M_sos)
pop(sos_box, T_FOUR, dur=0.22)
pulse(sos_box, T_911, T_SAT, period=0.40, amp=0.14, ip='BEZIER')

# ---------------------------------------------------------------- Zone C (Sky x = 2.0, z = 9.5): Apple Emergency SOS Satellite + Beam
sat_root = empty('SAT_root', (2.0, 1.2, 9.6))
box('SAT_body', -0.45, 0.45, -0.35, 0.35, -0.35, 0.35, M_sat_g, parent=sat_root)
box('SAT_wing_l', -1.85, -0.50, -0.40, 0.40, -0.04, 0.04, M_sat_b, parent=sat_root)
box('SAT_wing_r',  0.50,  1.85, -0.40, 0.40, -0.04, 0.04, M_sat_b, parent=sat_root)
cyl('SAT_dish', (0.0, 0.0, -0.55), 0.32, 0.25, M_white, down=True, parent=sat_root)

# Satellite Laser/SOS Beam from Canyon Car (-2.3, 1.0, 0.8) -> Satellite (2.0, 1.0, 9.2)
SAT_UP_PTS = [(-2.3, 0.8, 0.8), (-0.2, 0.8, 5.0), (2.0, 0.8, 9.1)]
sat_beam = pipe('PIPE_sat_beam', SAT_UP_PTS, R=0.055, bore=False)
extend(sat_beam, T_SAT - 0.2, T_SAT + 0.6)
flow('FLOW_sos_up', front(SAT_UP_PTS, y=0.70), T_SAT, T_END, speed=5.5, gap=0.9, r=0.09, m=M_sos)

# ---------------------------------------------------------------- Zone D (Rescue): Air Rescue 5 Helicopter descends at S11!
heli_root = empty('HELI_root', (-12.0, 1.2, 7.5))
box('HELI_cabin', -1.1, 1.1, -0.45, 0.45, -0.40, 0.45, M_heli, parent=heli_root)
box('HELI_tail',   1.1, 2.5, -0.10, 0.10,  0.05, 0.28, M_sos, parent=heli_root)
rotor = box('HELI_rotor', -1.8, 1.8, -0.08, 0.08, 0.52, 0.58, M_chassis, parent=heli_root)
key(rotor, 'rotation_euler', T_HELI - 0.5, (0.0, 0.0, 0.0), ip='LINEAR')
key(rotor, 'rotation_euler', T_END, (0.0, 0.0, math.radians(360 * 24)), ip='LINEAR')

key(heli_root, 'location', 0.0, (-14.0, 1.2, 8.0), ip='CONSTANT')
key(heli_root, 'location', T_HELI - 0.2, (-10.0, 1.2, 7.2), ip='SINE', ease='EASE_OUT')
key(heli_root, 'location', T_ALIVE + 0.5, (-2.3, 1.2, 4.6), ip='SINE', ease='EASE_IN_OUT')

# ---------------------------------------------------------------- 3D Billboard Tags
for nm, txt, tx, tz, t_in, t_out in [
    ('TAG_cliff',  '300 FT CANYON\nNO CELL SERVICE', -5.0, 3.2, T_CLIFF,  T_INSIDE),
    ('TAG_acc',    '256 G\nACCELEROMETER',            5.9, 4.1, T_ACCEL,  T_GYRO),
    ('TAG_gyro',   '3-AXIS\nGYROSCOPE',               7.1, 4.1, T_GYRO,   T_BARO),
    ('TAG_baro',   'BAROMETER\nAIRBAG PRESSURE',      5.9, 2.7, T_BARO,   T_MIC),
    ('TAG_mic',    'MICROPHONE\nCRASH AUDIO',         7.1, 2.7, T_MIC,    T_FOUR),
    ('TAG_sos',    '20s COUNTDOWN\nAUTO 911 CALL',    6.5, 1.6, T_TWENTY, T_SAT),
    ('TAG_sat',    'EMERGENCY SOS\nVIA SATELLITE',    2.0, 8.2, T_SAT,    T_HELI),
    ('TAG_heli',   'RESCUED IN\n30 MINUTES',         -2.3, 5.9, T_HELI,   T_END),
]:
    tg = label(nm, txt, x=tx, z=tz, size=0.25, y=-0.20, billboard=True)
    pop(tg, t_in, dur=0.24)
    vanish(tg, t_out, dur=0.20)

# ---------------------------------------------------------------- Camera Choreography
P_CLIFF  = pose(-5.8, 12.0, 2.8, 2.0)
P_CRASH  = pose(-2.8, 9.2, 1.6, 0.9)
P_IPHONE = pose(6.5, 8.5, 2.6, 2.2)
P_ACCEL  = pose(6.1, 5.4, 3.3, 3.0)
P_BARO   = pose(6.5, 5.6, 2.0, 1.8)
P_SOS    = pose(6.5, 6.2, 1.4, 1.1)
P_SAT    = pose(-0.2, 14.5, 5.2, 4.5)
P_HELI   = pose(-2.6, 10.2, 3.4, 2.6)

shot(0.0,     T_ZERO,   P_CLIFF,  push(P_CLIFF, 0.06, dx=1.6), mv=0.0, cut=True)
shot(T_ZERO,  T_INSIDE, P_CRASH,  push(P_CRASH, 0.06), mv=1.0)
shot(T_INSIDE,T_ACCEL,  P_IPHONE, push(P_IPHONE, 0.05), mv=0.8, cut=True)
shot(T_ACCEL, T_BARO,   P_ACCEL,  push(P_ACCEL, 0.04, dx=0.8), mv=0.9)
shot(T_BARO,  T_FOUR,   P_BARO,   push(P_BARO, 0.04, dx=0.4), mv=0.9)
shot(T_FOUR,  T_SAT,    P_SOS,    push(P_SOS, 0.06), mv=0.9)
shot(T_SAT,   T_HELI,   P_SAT,    push(P_SAT, 0.05), mv=1.2)
shot(T_HELI,  DUR,      P_HELI,   push(P_HELI, 0.05), mv=1.1)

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
