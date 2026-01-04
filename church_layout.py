# ==========================================
# Draw.io Blueprint with Real Seating Rows
# ==========================================

SCALE = 5  # pixels per meter

CHURCH_WIDTH_M  = 12.8
CHURCH_LENGTH_M = 9
ALTAR_DEPTH_M   = 2

LEFT_WIDTH_M   = 4.0
CENTER_WIDTH_M = 4.8
RIGHT_WIDTH_M  = 4.0
SEATING_DEPTH_M = CHURCH_LENGTH_M - ALTAR_DEPTH_M  # 9 - 2 = 7

# Seat geometry assumptions (same as earlier)
INCH_TO_M = 0.0254
SEAT_WIDTH_M = 20 * INCH_TO_M   # 20-inch chair ≈ 0.508 m
ROW_DEPTH_M = 0.9     # distance between rows
ROW_GAP_M   = 0.1     # visual gap between row rectangles

MARGIN_X = 20
MARGIN_Y = 20


def m_to_px(m):
    return m * SCALE


def rect_cell(cell_id, label, x_m, y_m, w_m, h_m, style=None):
    if style is None:
        style = "shape=rectangle;whiteSpace=wrap;html=1;"

    return f"""
    <mxCell id="{cell_id}" value="{label}"
        style="{style}" vertex="1" parent="1">
        <mxGeometry x="{MARGIN_X + m_to_px(x_m)}"
                    y="{MARGIN_Y + m_to_px(y_m)}"
                    width="{m_to_px(w_m)}"
                    height="{m_to_px(h_m)}"
                    as="geometry"/>
    </mxCell>
    """


def seating_rows(start_x_m, width_m, start_y_m, depth_m, section_name, start_id):
    cells = []
    num_rows = int(depth_m // ROW_DEPTH_M)

    for i in range(num_rows):
        row_y = start_y_m + (i * ROW_DEPTH_M)
        cells.append(
            rect_cell(
                cell_id=str(start_id + i),
                label=f"{section_name} Row {i+1}",
                x_m=start_x_m,
                y_m=row_y,
                w_m=width_m,
                h_m=ROW_DEPTH_M - ROW_GAP_M,
                style="shape=rectangle;whiteSpace=wrap;html=1;fillColor=#d0ffd0;strokeColor=#009900;"
            )
        )
    return cells


cells = []

# Outer church (id=2)
cells.append(rect_cell(
    "2",
    f"CHURCH {CHURCH_WIDTH_M}m x {CHURCH_LENGTH_M}m",
    0, 0,
    CHURCH_WIDTH_M,
    CHURCH_LENGTH_M,
    style="shape=rectangle;whiteSpace=wrap;html=1;strokeWidth=3;"
))

# Altar (id=3)
cells.append(rect_cell(
    "3",
    f"ALTAR (8m)",
    0, 0,
    CHURCH_WIDTH_M,
    ALTAR_DEPTH_M,
    style="shape=rectangle;whiteSpace=wrap;html=1;fillColor=#ffeeee;"
))

# LEFT Section (id=4)
cells.append(rect_cell(
    "4",
    f"LEFT SECTION ({LEFT_WIDTH_M}m)",
    0,
    ALTAR_DEPTH_M,
    LEFT_WIDTH_M,
    SEATING_DEPTH_M,
    style="shape=rectangle;whiteSpace=wrap;html=1;fillColor=#f0f9ff;"
))

# CENTER Section (id=5)
cells.append(rect_cell(
    "5",
    f"CENTER SECTION ({CENTER_WIDTH_M}m)",
    LEFT_WIDTH_M,
    ALTAR_DEPTH_M,
    CENTER_WIDTH_M,
    SEATING_DEPTH_M,
    style="shape=rectangle;whiteSpace=wrap;html=1;fillColor=#fff8e6;"
))

# RIGHT Section (id=6)
cells.append(rect_cell(
    "6",
    f"RIGHT SECTION ({RIGHT_WIDTH_M}m)",
    LEFT_WIDTH_M + CENTER_WIDTH_M,
    ALTAR_DEPTH_M,
    RIGHT_WIDTH_M,
    SEATING_DEPTH_M,
    style="shape=rectangle;whiteSpace=wrap;html=1;fillColor=#f9f0ff;"
))


# ROWS in left section (ids 100+)
cells += seating_rows(
    start_x_m=0,
    width_m=LEFT_WIDTH_M,
    start_y_m=ALTAR_DEPTH_M,
    depth_m=SEATING_DEPTH_M,
    section_name="LEFT",
    start_id=100
)

# ROWS in center section (ids 300+)
cells += seating_rows(
    start_x_m=LEFT_WIDTH_M,
    width_m=CENTER_WIDTH_M,
    start_y_m=ALTAR_DEPTH_M,
    depth_m=SEATING_DEPTH_M,
    section_name="CENTER",
    start_id=300
)

# ROWS in right section (ids 500+)
cells += seating_rows(
    start_x_m=LEFT_WIDTH_M + CENTER_WIDTH_M,
    width_m=RIGHT_WIDTH_M,
    start_y_m=ALTAR_DEPTH_M,
    depth_m=SEATING_DEPTH_M,
    section_name="RIGHT",
    start_id=500
)

xml = f"""
<mxfile host="app.diagrams.net">
  <diagram name="Synced Church Layout">
    <mxGraphModel>
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>

        {''.join(cells)}

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
"""

with open("church_synced_layout.drawio", "w", encoding="utf-8") as f:
    f.write(xml)

print("church_synced_layout.drawio created! Open it in Draw.io.")
