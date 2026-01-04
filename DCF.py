import math

# === BASIC DIMENSIONS (IN METERS) ===
CHURCH_WIDTH_M  = 12.8   # left <-> right
CHURCH_LENGTH_M = 9    # front (altar) <-> back
ALTAR_DEPTH_M   = 2     # depth of altar from the front wall into the hall

# 3 seating sections across the width
LEFT_WIDTH_M   = 4.0
CENTER_WIDTH_M = 4.8
RIGHT_WIDTH_M  = 4.0  # 4.0 + 4.8 + 4.0 = 12.8

# Seating depth (everything behind the altar)
INCH_TO_M = 0.0254
SEAT_WIDTH_M = 20 * INCH_TO_M   # 20-inch chair ≈ 0.508 m
SEATING_DEPTH_M = CHURCH_LENGTH_M - ALTAR_DEPTH_M  # 90 - 8 = 82

# === AREA-BASED CAPACITY (CODE STYLE) ===
# Ontario / Canadian style assembly factor often ~0.75 m²/person for non-fixed seating.
OCCUPANT_LOAD_FACTOR_M2_PER_PERSON = 0.75

total_floor_area_m2   = CHURCH_WIDTH_M * CHURCH_LENGTH_M
altar_area_m2         = CHURCH_WIDTH_M * ALTAR_DEPTH_M
seating_area_m2       = total_floor_area_m2 - altar_area_m2

code_max_capacity     = seating_area_m2 / OCCUPANT_LOAD_FACTOR_M2_PER_PERSON

# A more conservative design (more comfort/aisles): ~1.0 m² per person
DESIGN_AREA_PER_PERSON = 1.0
design_capacity        = seating_area_m2 / DESIGN_AREA_PER_PERSON

# === SEAT-BASED CAPACITY ESTIMATE ===
# Assumptions for one loose chair + circulation within the row
SEAT_WIDTH_M = 0.55   # side-to-side space per person in the row
ROW_DEPTH_M  = 0.9    # front-to-back spacing between rows

# Aisle / realism factor: we reduce raw seat count to account for aisles, gaps, etc.
AISLE_SAFETY_FACTOR = 0.90  # 90% of theoretical maximum

def seats_in_section(section_width_m: float, depth_m: float) -> dict:
    """Estimate seats in a rectangular seating block."""
    seats_per_row = math.floor(section_width_m / SEAT_WIDTH_M)
    num_rows      = math.floor(depth_m / ROW_DEPTH_M)
    raw_seats     = seats_per_row * num_rows
    adjusted_seats = int(raw_seats * AISLE_SAFETY_FACTOR)

    return {
        "section_width_m": section_width_m,
        "depth_m": depth_m,
        "seats_per_row": seats_per_row,
        "num_rows": num_rows,
        "raw_seats": raw_seats,
        "adjusted_seats": adjusted_seats,
    }

left = seats_in_section(LEFT_WIDTH_M, SEATING_DEPTH_M)
center = seats_in_section(CENTER_WIDTH_M, SEATING_DEPTH_M)
right = seats_in_section(RIGHT_WIDTH_M, SEATING_DEPTH_M)

seat_based_total_raw = left["raw_seats"] + center["raw_seats"] + right["raw_seats"]
seat_based_total_adj = left["adjusted_seats"] + center["adjusted_seats"] + right["adjusted_seats"]

# === PRINT SUMMARY ===
print("=== CHURCH GEOMETRY ===")
print(f"Total size: {CHURCH_WIDTH_M} m (W) x {CHURCH_LENGTH_M} m (L)")
print(f"Altar depth: {ALTAR_DEPTH_M} m")
print(f"Seating depth: {SEATING_DEPTH_M} m")
print(f"Seating area: {seating_area_m2:,.1f} m²\n")

print("=== AREA-BASED CAPACITY ESTIMATES ===")
print(f"Code-style max (0.75 m²/person): ~{code_max_capacity:,.0f} people")
print(f"Conservative design (1.0 m²/person): ~{design_capacity:,.0f} people\n")

print("=== SEAT-BASED ESTIMATE BY SECTION ===")
for name, sec in [("LEFT", left), ("CENTER", center), ("RIGHT", right)]:
    print(f"{name} SECTION ({sec['section_width_m']} m wide):")
    print(f"  Seats per row: {sec['seats_per_row']}")
    print(f"  Number of rows: {sec['num_rows']}")
    print(f"  Raw seats (no aisles deducted): {sec['raw_seats']:,}")
    print(f"  Adjusted seats (with {int(AISLE_SAFETY_FACTOR*100)}% factor): {sec['adjusted_seats']:,}")
    print()

print("=== TOTAL SEAT-BASED ESTIMATE ===")
print(f"Total raw seats (no aisle deduction): {seat_based_total_raw:,}")
print(f"Total adjusted seats (with aisles):   {seat_based_total_adj:,}")
print("\nNOTE:")
print("- 'Code-style max' is based purely on area and a standard factor (0.75 m²/person).")
print("- 'Seat-based adjusted' is a more realistic number once you include seat spacing and aisles.")
print("- Final legal capacity MUST come from an architect/engineer and your city/fire authority.")
