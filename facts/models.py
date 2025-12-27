from experta import Fact

class Engine(Fact):
    """
    Attributes:
    - code: (N47, B47, N57, N20, N52, N53, N55, N63, S63)
    - fuel: (Diesel, Petrol)
    """
    pass

class Vehicle(Fact):
    """
    Attributes:
    - model: (518d, 520d, 530d, 535i, M5, etc.)
    - year: (int)
    - mileage: (int)
    - drivetrain: (xDrive, RWD)
    - transmission_type: (Manual, Automatic)
    """
    pass

class Symptom(Fact):
    """
    Attributes:
    - type: (rattle, knocking, power_loss, vibration, jerkiness, oil_leak, smoke, slipping, clunking)
    - location: (rear_engine, bottom_end, front_engine, front_axle, center_chassis)
    - condition: (cold_start, gear_change, idle, under_load, short_trips)
    - color: (blue, white, black)
    """
    pass

class Maintenance(Fact):
    """
    Attributes:
    - fluid_service: (bool)
    """
    pass

# ADDED: To satisfy the import in drivetrain.py
class Transmission(Fact):
    """
    Used for specific gearbox-related facts.
    """
    pass

class Drivetrain(Fact):
    """
    Used for specific drivetrain component facts if needed.
    """
    pass

class ComparisonRequest(Fact):
    """
    Attributes:
    - engines: (list of strings, e.g., ['N47', 'N57'])
    """
    pass

class SpecRequest(Fact):
    """
    Attributes:
    - category: (power, torque, consumption, acceleration, top_speed, dimensions, wheels, all)
    """
    pass