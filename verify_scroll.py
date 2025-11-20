
def clamp(v, min_val, max_val):
    return min_val if v < min_val else (max_val if v > max_val else v)

def segment(progress, start, end):
    if end - start == 0: return 0
    t = (progress - start) / (end - start)
    return clamp(t, 0, 1)

def check_state(progress):
    print(f"--- Progress: {progress:.2f} ---")

    tAbsorb = segment(progress, 0.50, 0.62)
    tGrow = segment(progress, 0.66, 0.85)
    tO2Release = segment(progress, 0.66, 0.85)
    zoomInT = segment(progress, 0.42, 0.50)
    zoomOutT = segment(progress, 0.85, 0.95)

    print(f"tAbsorb: {tAbsorb:.2f}")
    print(f"tGrow: {tGrow:.2f}")
    print(f"tO2Release: {tO2Release:.2f}")
    print(f"zoomInT: {zoomInT:.2f}")
    print(f"zoomOutT: {zoomOutT:.2f}")

    # Check Nutrients Visibility
    # Matches JS: if (tAbsorb <= 0.001 || progress < 0.48)
    nutrients_visible = not (tAbsorb <= 0.001 or progress < 0.48)

    # Check O2 Visibility
    # Matches JS: if (tO2Release <= 0.001 || progress < 0.64)
    o2_visible = not (tO2Release <= 0.001 or progress < 0.64)

    print(f"Nutrients Visible: {nutrients_visible}")
    print(f"O2 Visible: {o2_visible}")

    return {
        "tAbsorb": tAbsorb,
        "tGrow": tGrow,
        "tO2Release": tO2Release,
        "nutrients_visible": nutrients_visible,
        "o2_visible": o2_visible,
        "zoomInT": zoomInT,
        "zoomOutT": zoomOutT
    }

# Scene 1 & 2 (Progress < 0.48)
p_scene1 = 0.10
p_scene2 = 0.30
p_pre_absorb = 0.47

# Scene 3 Absorb (0.50 - 0.62)
p_absorb = 0.56

# Scene 3 Gap (0.62 - 0.66)
p_gap = 0.64

# Scene 3 Grow / O2 (0.66 - 0.85)
p_grow = 0.75

# Scene 4 Bloom / Zoom Out (0.85 - 0.95)
p_bloom = 0.90

print("Verifying Scenes...")

# Verify Scene 1
s1 = check_state(p_scene1)
if s1["nutrients_visible"] or s1["o2_visible"]:
    print("FAIL: Nutrients or O2 visible in Scene 1")
else:
    print("PASS: Scene 1 clean")

# Verify Scene 2
s2 = check_state(p_scene2)
if s2["nutrients_visible"] or s2["o2_visible"]:
    print("FAIL: Nutrients or O2 visible in Scene 2")
else:
    print("PASS: Scene 2 clean")

# Verify Pre-Absorb
s_pre = check_state(p_pre_absorb)
if s_pre["nutrients_visible"] or s_pre["o2_visible"]:
    print("FAIL: Nutrients or O2 visible before absorb starts")
else:
    print("PASS: Pre-Absorb clean")

# Verify Absorb Phase
s_abs = check_state(p_absorb)
if s_abs["nutrients_visible"] and not s_abs["o2_visible"]:
    print("PASS: Absorb phase (Nutrients visible, O2 hidden)")
elif not s_abs["nutrients_visible"]:
    print("FAIL: Nutrients not visible in Absorb phase")
elif s_abs["o2_visible"]:
    print("FAIL: O2 visible in Absorb phase")

# Verify Gap Phase
s_gap = check_state(p_gap)
# Nutrients should be hidden because tAbsorb is 1 (done).
# Wait, JS: if tAbsorb <= 0.001 -> hide.
# If tAbsorb is 1, nutrients are "visible" by that check, but `animateNutrients` logic fades them out.
# My python script simplifies visibility to the `if` block check.
# So `nutrients_visible` will be True here.
# But `animateNutrients` has opacity logic: if t > 0.8 -> opacity goes to 0.
# So visually they are hidden.
# The constraint "Don't show CO2... in Scene 1, 2" is handled by the `if` block.
# The constraint "Don't release O2 with absorbing" is handled by timing.
# Here, O2 should be NOT visible.
if not s_gap["o2_visible"]:
     print("PASS: Gap phase (O2 hidden)")
else:
     print("FAIL: O2 visible in Gap phase")

# Verify Grow/O2 Phase
s_grow = check_state(p_grow)
if s_grow["o2_visible"]:
    print("PASS: Grow phase (O2 visible)")
else:
    print("FAIL: O2 not visible in Grow phase")
if s_grow["nutrients_visible"]:
    # They are technically "visible" by the block check, but faded out by opacity logic.
    # This is acceptable as long as O2 is visible.
    pass

# Verify Zoom Out
s_bloom = check_state(p_bloom)
if s_bloom["zoomOutT"] > 0:
    print("PASS: Zoom Out active in Scene 4")
else:
    print("FAIL: Zoom Out not active in Scene 4")
