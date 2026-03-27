#Ahmed Hassan 26022026
#This code suggest the suitable HEAVY DUTY GRATING size based on the tyre print load, dimensions and the Equivalent span.  
#The defined data for 24W102 , material ASTM A1011CS Grade 250, Design Code: NAAMM MBG 534-19, smooth surface
# The data minimum span is 305 and minimum size of grating 25x6. The data maximum span is 2438 and maximum grating size 76x10  
import streamlit as st
import numpy as np
from PIL import Image

# --- CONFIG & STYLING ---
st.set_page_config(page_title="Grating Selector Tool", layout="centered")

# --- DATABASE ---
GRATING_DATABASE = {
    "25 x 6": {"weight": 58.5, "data": {305:[51.9,0.4], 457:[34.6,0.9], 610:[25.9,1.7], 762:[20.8,2.6], 915:[17.3,3.8], 1067:[14.8,5.2], 1219:[13.0,6.7], 1372:[11.5,8.5], 1524:[10.4,10.5], 1677:[9.4,12.7]}},
    "32 x 6": {"weight": 71.9, "data": {305:[81.3,0.3], 457:[54.2,0.8], 610:[40.7,1.3], 762:[32.5,2.1], 915:[27.1,3.0], 1067:[23.2,4.1], 1219:[20.3,5.4], 1372:[18.1,6.8], 1524:[16.3,8.4], 1677:[14.8,10.2], 1829:[13.6,12.1], 1981:[12.5,14.2]}},
    "38 x 6": {"weight": 85.1, "data": {305:[116.7,0.3], 457:[77.8,0.6], 610:[58.4,1.1], 762:[46.7,1.8], 915:[38.9,2.5], 1067:[33.4,3.4], 1219:[29.2,4.5], 1372:[25.9,5.7], 1524:[23.3,7.0], 1677:[21.2,8.5], 1829:[19.5,10.1], 1981:[18.0,11.8], 2134:[16.7,13.7], 2286:[15.6,15.8]}},
    "51 x 6": {"weight": 111.7, "data": {305:[207.4,0.2], 457:[138.3,0.5], 610:[103.7,0.8], 762:[83.0,1.3], 915:[69.2,1.9], 1067:[59.3,2.6], 1219:[51.9,3.4], 1372:[46.1,4.3], 1524:[41.5,5.3], 1677:[37.7,6.4], 1829:[34.6,7.6], 1981:[31.9,8.9], 2134:[29.6,10.3], 2286:[27.7,11.8], 2438:[25.9,13.4]}},
    "38 x 10": {"weight": 124.4, "data": {305:[173.2,0.3], 457:[115.5,0.6], 610:[86.6,1.1], 762:[69.3,1.8], 915:[57.8,2.5], 1067:[49.5,3.4], 1219:[43.3,4.5], 1372:[38.5,5.7], 1524:[34.7,7.0], 1677:[31.5,8.5], 1829:[28.9,10.1], 1981:[26.7,11.8], 2134:[24.8,13.7], 2286:[23.2,15.8], 2438:[21.7,17.9]}},
    "64 x 6": {"weight": 138.3, "data": {305:[324.1,0.2], 457:[216.1,0.5], 610:[162.1,0.8], 762:[129.7,1.1], 915:[108.1,1.5], 1067:[92.6,2.1], 1219:[81.1,2.7], 1372:[72.1,3.4], 1524:[64.9,4.2], 1677:[59.0,5.1], 1829:[54.0,6.1], 1981:[49.9,7.1], 2134:[46.3,8.2], 2286:[43.2,9.5], 2438:[40.5,10.8]}},
    "76 x 6": {"weight": 164.8, "data": {305:[466.7,0.1], 457:[311.2,0.3], 610:[233.4,0.6], 762:[186.8,0.9], 915:[155.6,1.3], 1067:[133.4,1.7], 1219:[116.7,2.2], 1372:[103.8,2.8], 1524:[93.4,3.5], 1677:[84.9,4.2], 1829:[77.8,5.0], 1981:[71.8,5.9], 2134:[66.7,6.9], 2286:[62.3,7.9], 2438:[58.4,9.0]}},
    "76 x 10": {"weight": 245.0, "data": {305:[692.8,0.1], 457:[462.0,0.3], 610:[346.5,0.6], 762:[277.2,0.9], 915:[231.0,1.3], 1067:[198.0,1.7], 1219:[173.3,2.2], 1372:[154.0,2.8], 1524:[138.6,3.5], 1677:[126.0,4.2], 1829:[115.5,5.0], 1981:[106.6,5.9], 2134:[99.0,6.9], 2286:[92.4,7.9], 2438:[86.7,9.0]}}
}

CONV = 9.80665

# --- LOGIC ---
def interpolate_capacity(target_span, data):
    spans = sorted(data.keys())
    if target_span < spans[0] or target_span > spans[-1]: return None
    xp = spans
    fp_c = [data[s][0] for s in spans]
    fp_dc = [data[s][1] for s in spans]
    return np.interp(target_span, xp, fp_c), np.interp(target_span, xp, fp_dc)

# --- UI ---
st.title("Grating Selector Tool")
st.markdown("---")

# Header Logo
try:
    image = Image.open("logo.png")
    st.image(image, use_container_width=True)
except:
    st.info("💡 [ Logo Not Found ]")

# Input Section
st.subheader("Input Parameters")
col1, col2 = st.columns(2)

with col1:
    load_type = st.selectbox("Input Load Type", ["kN", "Tons"])
    if load_type == "kN":
        w_load_kn = st.number_input("Wheel Load [kN]", min_value=0.0, value=32.509, step=1.0)
    else:
        w_load_tons = st.number_input("Wheel Load [Tons]", min_value=0.0, value=3.315, step=0.1)
        w_load_kn = w_load_tons * CONV

with col2:
    t_width = st.number_input("Tyre Width [mm]", min_value=1.0, value=215.0)
    span = st.number_input("Equivalent Span [mm]", min_value=305.0, max_value=2438.0, value=350.0)

# Calculation
if st.button("Calculate Best Fit", type="primary"):
    req_c = w_load_kn / (t_width / 1000)
    best_fit = None
    alternatives = []

    for size, info in GRATING_DATABASE.items():
        res = interpolate_capacity(span, info['data'])
        if not res: continue
        cap, dc_table = res
        
        if cap >= req_c:
            if not best_fit: 
                best_fit = {"size": size, "weight": info['weight'], "cap": cap, "def": (req_c/cap)*dc_table}
        elif ((req_c - cap) / req_c) * 100 <= 10.0:
            alt_def = (req_c / cap) * dc_table
            alternatives.append((size, info['weight'], cap, ((req_c-cap)/req_c)*100, alt_def))

    # Output Display
    st.markdown("---")
    st.subheader("Results")
    st.metric(label="Required Capacity", value=f"{req_c:.2f} kN/m")

    if best_fit:
        st.success(f"**RECOMMENDED (Safe): {best_fit['size']}**")
        res_col1, res_col2, res_col3 = st.columns(3)
        res_col1.write(f"**Weight:** {best_fit['weight']} kg/m²")
        res_col2.write(f"**Capacity:** {best_fit['cap']:.2f} kN/m")
        res_col3.write(f"**Deflection:** {best_fit['def']:.2f} mm")
    else:
        st.error("No grating size found within safety limits for this span.")

    if alternatives:
        st.info("Closest alternatives within -10% tolerance:")
        for alt in alternatives:
            st.write(f"👉 **{alt[0]}** ({alt[1]} kg/m²) | Cap: {alt[2]:.2f} kN/m (-{alt[3]:.1f}%) | Def: {alt[4]:.2f} mm")

# --- FOOTER ---
st.markdown("---")
st.caption("""
**Notes:**
* Wheel load: Defined as the tyre print load per individual tyre.
* Tyre width: Measured perpendicular to the bearing bars.
* Span Limits: 305 mm to 2438 mm.
* Grating Size: Between 25 x 6 mm and 76 x 10 mm.
* Material: 24W102 | ASTM A1011 CS Grade 250.
* Design Standards: NAAMM MBG 534-19 (Smooth surface).
*Design Criteria: Allowable fibre stress: 137.9 MPa.
* AHMED HASSAN 26/02/2026
""")
