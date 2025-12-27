
# specs.py

# --- 1. MODEL-SPECIFIC ENGINE DATA ---
CAR_SPECS = {
    # --- DIESEL ---
    "518d": {
        "power": "143 hp (N47) / 150 hp (B47)",
        "torque": "360 Nm",
        "consumption": "4.5 - 5.0 L/100km",
        "acceleration": "9.6 s (0-100 km/h)",
        "top_speed": "214 km/h"
    },
    "520d": {
        "power": "184 hp (N47) / 190 hp (B47)",
        "torque": "380 Nm (N47) / 400 Nm (B47)",
        "consumption": "4.7 - 5.3 L/100km",
        "acceleration": "8.1 s (N47) / 7.9 s (B47)",
        "top_speed": "227 km/h"
    },
    "525d": {
        "power": "204 hp (2010-2011 3.0L N57 6-cyl) / 218 hp (2011+ 2.0L N47 Bi-Turbo)",
        "torque": "450 Nm",
        "consumption": "5.0 - 6.2 L/100km",
        "acceleration": "7.2 s (3.0L) / 7.0 s (2.0L)",
        "top_speed": "243 km/h"
    },
    "530d": {
        "power": "245 hp (2010-2011) / 258 hp (2011+ incl. LCI)",
        "torque": "540 Nm (245hp) / 560 Nm (258hp)",
        "consumption": "5.5 - 6.5 L/100km",
        "acceleration": "6.3 s (245hp) / 6.0 s (258hp)",
        "top_speed": "250 km/h (Electronically Limited)"
    },
    "535d": {
        "power": "300 hp (Pre-LCI) / 313 hp (LCI)",
        "torque": "600 Nm / 630 Nm",
        "consumption": "6.0 - 7.0 L/100km",
        "acceleration": "5.7 s (300hp) / 5.5 s (313hp)",
        "top_speed": "250 km/h (Electronically Limited)"
    },
    "M550d": {
        "power": "381 hp (Tri-Turbo)",
        "torque": "740 Nm",
        "consumption": "6.5 - 8.0 L/100km",
        "acceleration": "4.7 s",
        "top_speed": "250 km/h (Electronically Limited)"
    },

    # --- PETROL ---
    "520i": {
        "power": "184 hp",
        "torque": "270 Nm",
        "consumption": "6.5 - 7.5 L/100km",
        "acceleration": "7.9 s",
        "top_speed": "227 km/h"
    },
    "528i": {
        "power": "245 hp (N20 4-cyl) / 258 hp (N52/N53 6-cyl)",
        "torque": "350 Nm (N20) / 310 Nm (N52)",
        "consumption": "7.0 - 8.5 L/100km",
        "acceleration": "6.2 s (N20) / 6.6 s (N52)",
        "top_speed": "250 km/h"
    },
    "530i": {
        "power": "272 hp (N53 3.0L 6-cyl)",
        "torque": "310 Nm",
        "consumption": "7.6 - 8.0 L/100km",
        "acceleration": "6.5 s (0-100 km/h)",
        "top_speed": "250 km/h (Electronically Limited)"
    },
    "535i": {
        "power": "306 hp",
        "torque": "400 Nm",
        "consumption": "8.5 - 10.0 L/100km",
        "acceleration": "5.8 s",
        "top_speed": "250 km/h (Electronically Limited)"
    },
    "550i": {
        "power": "408 hp (N63) / 450 hp (N63TU)",
        "torque": "600 Nm / 650 Nm",
        "consumption": "10.0 - 13.0 L/100km",
        "acceleration": "5.0 s (N63) / 4.4 s (N63TU)",
        "top_speed": "250 km/h (Electronically Limited)"
    },
    "M5": {
        "power": "560 hp (Standard) / 575 hp (Competition)",
        "torque": "680 Nm",
        "consumption": "14.0 L/100km+",
        "acceleration": "4.4 s (Standard) / 4.2 s (Competition)",
        "top_speed": "250 km/h (305 km/h with M Driver's Package)"
    }
}

# --- 2. UNIVERSAL CHASSIS DATA (Sedan Only) ---
COMMON_F10_SPECS = {
    "dimensions": (
        "* **Length:** 4,899 mm\n"
        "* **Width:** 1,860 mm (excl. mirrors)\n"
        "* **Height:** 1,464 mm\n"
        "* **Trunk Capacity:** 520 Liters"
    ),
    "wheels": (
        "* **17-inch:** 225/55 R17 (Base)\n"
        "* **18-inch:** 245/45 R18 (Square) or 275/40 R18 (Rear Staggered)\n"
        "* **19-inch:** 245/40 R19 (Front) / 275/35 R19 (Rear)\n"
        "* **20-inch:** 245/35 R20 (Front) / 275/30 R20 (Rear)"
    )
}

def get_specs(model, category="all"):
    """
    Fetches specs for a model.
    'category' options: 'power', 'torque', 'consumption', 'acceleration', 'top_speed', 'dimensions', 'wheels', or 'all'.
    """
    # 1. Normalization and Lookup
    data = CAR_SPECS.get(model, None)
    if not data:
        # Fallback case-insensitive search
        for key in CAR_SPECS:
            if key.lower() == model.lower():
                data = CAR_SPECS[key]
                break
    
    if not data:
        return ""

    # 2. Map synonyms to keys
    cat = category.lower()
    
    # We use .get() here to prevent KeyErrors if data is missing
    if cat in ['power', 'hp', 'horsepower']:
        return f"\n\n🐎 **Power ({model}):** {data.get('power', 'N/A')}"
    
    elif cat in ['torque', 'nm']:
        return f"\n\n💪 **Torque ({model}):** {data.get('torque', 'N/A')}"
    
    elif cat in ['consumption', 'mpg', 'fuel', 'economy']:
        return (f"\n\n⛽ **Fuel Economy ({model}):** {data.get('consumption', 'N/A')}\n"
                f"*_Note: Real-world figures may be higher._*")
    
    elif cat in ['acceleration', '0-100', '0-60']:
        return f"\n\n⏱️ **0-100 km/h ({model}):** {data.get('acceleration', 'N/A')}"
    
    elif cat in ['top_speed', 'max_speed']:
        return f"\n\n🚀 **Top Speed ({model}):** {data.get('top_speed', 'N/A')}"
    
    elif cat in ['dimensions', 'size', 'length', 'width']:
        return f"\n\n📐 **Dimensions (F10 Sedan):**\n{COMMON_F10_SPECS['dimensions']}"

    elif cat in ['wheels', 'tires', 'tyres']:
        return f"\n\n🛞 **Factory Wheel and Tire Sizes:**\n{COMMON_F10_SPECS['wheels']}"

    else:
        # 3. Default: Return Full Spec Sheet
        return (f"\n\n📊 **Performance Specs ({model}):**\n"
                f"* **Power:** {data.get('power', 'N/A')}\n"
                f"* **Torque:** {data.get('torque', 'N/A')}\n"
                f"* **Acceleration (0-100 km/h):** {data.get('acceleration', 'N/A')}\n"
                f"* **Top Speed:** {data.get('top_speed', 'N/A')}\n"
                f"* **Fuel Economy:** {data.get('consumption', 'N/A')} (Combined)\n"
                f"*_Note: Real-world consumption is often higher._*\n\n"
                f"📐 **Dimensions & Chassis:**\n"
                f"{COMMON_F10_SPECS['dimensions']}\n\n"
                f"🛞 **Factory Wheel and Tire Sizes:**\n"
                f"{COMMON_F10_SPECS['wheels']}")