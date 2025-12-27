import re
from unittest import case
from facts.models import Engine, Vehicle, Symptom, ComparisonRequest, Maintenance, SpecRequest

def parse_input_to_facts(engine_instance, prompt, sidebar_data):
    p = prompt.lower()
    known_engines = ['n47', 'b47', 'n57', 'n20', 'n55', 'n63', 's63', 'n52', 'n53']
    found_engines = [code for code in known_engines if code.lower() in p]

    # CASE A: COMPARISON (Stop immediately if 2+ engines found)
    # This prevents the default N47 rule from firing during comparisons
    if len(found_engines) >= 2:
        formatted_engines = [e.upper() for e in found_engines]
        engine_instance.declare(ComparisonRequest(engines=formatted_engines))
        return

    # CASE B: SINGLE ENGINE (Capture for later override)
    explicit_engine_code = found_engines[0].upper() if len(found_engines) == 1 else None
    
    # CASE C: MAINTENANCE INTENT (Check for fluid/service questions)
    if any(x in p for x in ['fluid', 'oil', 'service', 'maintenance', 'change']):
        engine_instance.declare(Maintenance(fluid_service=False))

    # --- 1. YEAR & FACELIFT DETECTION ---
    year_match = re.search(r'\b(201[0-9])\b', p)
    year = int(year_match.group(1)) if year_match else sidebar_data.get('year', 2012)
    
    is_lci = True if year >= 2014 or any(x in p for x in ['lci', 'facelift', 'post']) else False
    if any(x in p for x in ['pre-lci', 'pre-facelift']): is_lci = False

    # --- 2. ROBUST MILEAGE EXTRACTION ---
    mileage = None
    
    # A. Explicit Units: "150k", "150,000 km", "150 miles"
    # Matches "150k", "120.5k"
    unit_match = re.search(r'\b(\d+(?:[.,]\d+)?)\s*(k|km|miles)\b', p)
    if unit_match:
        val = float(unit_match.group(1).replace(',', ''))
        # If 'k' or 'km' is present, treat as thousands or unit
        if 'k' in unit_match.group(0): 
            mileage = int(val * 1000)
        else:
            mileage = int(val)

    # B. Raw Large Numbers: "120000", "150000"
    # STRICT RULE: Must be 5+ digits to avoid matching "520d" (3 digits) or "2012" (4 digits)
    if not mileage:
        raw_match = re.search(r'\b(\d{5,})\b', p) 
        if raw_match:
            mileage = int(raw_match.group(1).replace(',', ''))

    # C. Fallback to Sidebar/Test Defaults
    # This is critical for tests like "Petrol Cooling System" where no mileage is typed
    if not mileage:
        mileage = int(sidebar_data.get('mileage', 160000))

    # --- 3. MODEL & ENGINE MAPPING ---
# --- 3. MODEL & ENGINE MAPPING ---
    model_lookup = {
        "518d": ("518d", "N47"), "520d": ("520d", "N47"), "525d": ("525d", "N47"), 
        "530d": ("530d", "N57"), "535d": ("535d", "N57"), "m550d": ("M550d", "N57"),
        "520i": ("520i", "N20"), "528i": ("528i", "N20"), "530i": ("530i", "N55"),
        "535i": ("535i", "N55"), "550i": ("550i", "N63"), "m5": ("M5", "S63") 
    }
    
    # Strict Pattern: Matches "520d", "530i", "M5" (Ignores "520")
    strict_pattern = r"(?i)\b(m5|m550d|5(?:18|20|23|25|28|30|35|50)[di])\b"
    match = re.search(strict_pattern, p)
    
    # Ambiguity Check: Finds bare numbers like "520" to force user clarification
    if not match:
        ambiguous_pattern = r"(?i)\b(5(?:18|20|23|25|28|30|35|50))\b"
        ambiguous_match = re.search(ambiguous_pattern, p)
        if ambiguous_match:
            raise ValueError(f"Ambiguous model '{ambiguous_match.group(1)}' detected. Please specify '{ambiguous_match.group(1)}d' (Diesel) or '{ambiguous_match.group(1)}i' (Petrol).")

    # Resolve Model & Engine
    if match:
        found_token = match.group(1).lower()
        found_key = next((k for k in model_lookup if k.lower() == found_token), None)
        
        if found_key:
            model, engine_code = model_lookup[found_key]
        else:
            model, engine_code = sidebar_data.get('model', '520d'), sidebar_data.get('engine_code', 'N47')
    else:
        model = sidebar_data.get('model', '520d')
        engine_code = sidebar_data.get('engine_code', 'N47')
    
    # Engine Overrides
    if model == "520d" and is_lci: engine_code = "B47"
    if model == "550i" and is_lci: engine_code = "N63TU"

    # --- 4. DECLARE VEHICLE FACTS ---
    drivetrain = 'xDrive' if any(x in p for x in ['xdrive', 'awd', '4wd']) else sidebar_data.get('drivetrain', 'RWD')
    trans_type = 'Manual' if any(x in p for x in ['manual', 'stick']) else sidebar_data.get('transmission', 'Automatic')

    # OVERRIDE: If user typed an engine (e.g. "N55"), ignore sidebar/model default
    if explicit_engine_code:
        engine_code = explicit_engine_code

    engine_instance.declare(Vehicle(
        model=model,
        year=year,
        mileage=mileage,
        drivetrain=drivetrain,
        transmission_type=trans_type
    ))
    
    engine_instance.declare(Engine(
        code=engine_code,
        fuel='Diesel' if 'd' in model.lower() or 'm550d' in model.lower() else 'Petrol'
    ))
    spec_category = None
    
    if any(x in p for x in ['hp', 'horsepower', 'power', 'output']):
        spec_category = 'power'
    elif any(x in p for x in ['torque', 'nm', 'newton']):
        spec_category = 'torque'
    elif any(x in p for x in ['consumption', 'fuel', 'mpg', 'economy', 'l/100']):
        spec_category = 'consumption'
    elif any(x in p for x in ['0-100', 'acceleration', 'fast', 'sprint']):
        spec_category = 'acceleration'
    elif any(x in p for x in ['top speed', 'max speed', 'how fast']):
        spec_category = 'top_speed'
    elif any(x in p for x in ['wheel', 'tire', 'tyre', 'rim']):
        spec_category = 'wheels'
    elif any(x in p for x in ['dimension', 'width', 'length', 'height', 'size', 'boot', 'trunk']):
        spec_category = 'dimensions'
    elif any(x in p for x in ['specs', 'specification', 'stats', 'data']):
        spec_category = 'all'

    if spec_category:
        engine_instance.declare(SpecRequest(category=spec_category))
    # --- 5. SYMPTOM MAPPING ---
    s_type = None

    if 'rough' in p and 'idle' in p:
        s_type = 'rough_idle'      
        
    elif 'rough' in p and 'run' in p:
        s_type = 'rough_running'    

    elif any(x in p for x in ['knock', 'thump', 'thud', 'tap']):
        s_type = 'knocking'

    # This block catches "jerking", "stuttering", OR any leftover "rough" inputs
    elif any(x in p for x in ['jerk', 'stutter', 'hesit', 'kick', 'rough']):
        # Sub-logic: Is this transmission related?
        if any(x in p for x in ['shift', 'gear', 'trans']):
            s_type = 'jerkiness'    # Triggers ZF8HP Rule ("Rough shifting")
        else:
            s_type = 'jerking'      # Triggers xDrive/Drivetrain Rules

    elif any(x in p for x in ['leak', 'oil', 'drip', 'puddle']):
        s_type = 'oil_leak'

    elif any(x in p for x in ['smoke', 'exhaust', 'fumes']):
        s_type = 'smoke'

    elif any(x in p for x in ['slip', 'flare', 'revs']):
        s_type = 'slipping'

    elif any(x in p for x in ['clunk', 'bang']):
        s_type = 'clunking'

    elif any(x in p for x in ['rattle', 'clatter', 'noise', 'whine', 'chain']):
        s_type = 'rattle'

    elif any(x in p for x in ['power', 'boost', 'limp', 'lag']):
        s_type = 'power_loss'

    elif any(x in p for x in ['vibrate', 'vibration', 'shake']):
        s_type = 'vibration'

    if s_type:
        loc = 'general'
        if 'rear' in p: loc = 'rear_engine'
        elif any(x in p for x in ['bottom', 'under', 'lower']): loc = 'bottom_end'
        elif any(x in p for x in ['front', 'hood']): 
            # Differentiate front axle vs front engine
            loc = 'front_axle' if any(x in p for x in ['axle', 'wheel', 'boot']) else 'front_engine'
        elif any(x in p for x in ['center', 'middle']): loc = 'center_chassis'
        
        cond = 'constant'
        if any(x in p for x in ['cold', 'morning']) or s_type == 'rattle': cond = 'cold_start'
        elif any(x in p for x in ['load', 'accel', 'gas']): cond = 'under_load'
        elif 'idle' in p: cond = 'idle'
        elif any(x in p for x in ['shift', 'gear', 'change']): cond = 'gear_change'
        elif any(x in p for x in ['short', 'city']): cond = 'short_trips'
        
        col = None
        if 'white' in p: col = 'white'
        elif 'blue' in p: col = 'blue'
        elif 'black' in p: col = 'black'
        
        engine_instance.declare(Symptom(type=s_type, location=loc, condition=cond, color=col))
