def clamp(v, min_val, max_val):
    return max(min(v, max_val), min_val)

def segment(progress, start, end):
    t = (progress - start) / (end - start)
    return clamp(t, 0, 1)

def check_segments():
    print("Progress | tAbsorb | tGrow | tO2Release | Zoom | Scene 3 Active?")
    print("-" * 70)
    # Check specific points of interest
    points = [0.40, 0.45, 0.50, 0.60, 0.65, 0.70, 0.80, 0.85, 0.90]
    for progress in points:
        tAbsorb = segment(progress, 0.50, 0.65)
        tGrow = segment(progress, 0.65, 0.85)
        tO2Release = segment(progress, 0.65, 0.85)
        zoomInT = segment(progress, 0.42, 0.50)

        print(f"{progress:.2f}     | {tAbsorb:.2f}    | {tGrow:.2f}  | {tO2Release:.2f}       | {zoomInT:.2f}")

check_segments()
