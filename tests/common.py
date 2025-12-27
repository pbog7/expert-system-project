from rules.diesel import DieselRules
from rules.petrol import PetrolRules
from rules.drivetrain import DrivetrainRules
from input_parser import parse_input_to_facts
from facts.models import Maintenance

# 1. Setup the Engine
class TestEngine(DieselRules, PetrolRules, DrivetrainRules):
    def reset(self, **kwargs):
        # 1. Call the parent reset() to clear the engine memory
        super().reset(**kwargs)
        # 2. Initialize the response string so rules can append (+=) to it
        self.response = ""

def run_ambiguity_test(user_input):
    """
    Specifically tests if the parser correctly REJECTS ambiguous models.
    Passes if a ValueError is raised. Fails if the code runs without error.
    """
    print(f"\n🔹 TEST: Ambiguity Validation for '{user_input}'")
    
    # Minimal setup needed just to run the parser
    expert = TestEngine() 
    sidebar_defaults = {'model': '520d', 'engine_code': 'N47'}
    
    try:
        # We expect this to CRASH with ValueError
        parse_input_to_facts(expert, user_input, sidebar_defaults)
        
        # If we get here, the test FAILED because it didn't block the bad input
        print(f"   ❌ FAIL: Parser accepted '{user_input}' (It should have raised an error).")
        
    except ValueError as e:
        # If we catch the error, the test PASSED
        print(f"   ✅ PASS: Correctly blocked input.")
        print(f"      Error message caught: \"{e}\"")
        
    except Exception as e:
        print(f"   ⚠️ WARNING: Caught unexpected error type: {type(e)}")
    
    print("-" * 60)

def run_diagnostic_test(test_name, user_input, expected_outcome_snippet="", override_mileage=None):
    # Default Sidebar Data
    sidebar_defaults = {
        'model': '520d',
        'engine_code': 'N47',
        'year': 2012,
        'mileage': override_mileage if override_mileage else 120000, 
        'drivetrain': 'RWD',
        'transmission': 'Automatic',
        'maintenance': {} 
    }

    print(f"\n🔹 TEST: {test_name}")
    print(f"   Input: \"{user_input}\"")

    expert = TestEngine()
    expert.reset()
    
    # Run the Parser
    parse_input_to_facts(expert, user_input, sidebar_defaults)
    
    # Manually inject Maintenance fact for the specific 'Lifetime Fluid' test
    if "fluid" in test_name.lower():
        expert.declare(Maintenance(fluid_service=False))

    expert.run()
    
    # Check if response is effectively empty (whitespace or empty string)
    raw_response = getattr(expert, 'response', "")
    
    if not raw_response.strip():
        response = "❌ NO RULE MATCHED"
    else:
        response = raw_response
    
    # --- PRINT THE FULL RESPONSE HERE ---
    print(f"   📝 RESPONSE:\n   {response}")
    
    # Validation Logic
    if "NO RULE MATCHED" in response:
        print(f"   ❌ FAIL: Rule did not fire.")
    elif expected_outcome_snippet.lower() in response.lower():
        print(f"   ✅ PASS")
    else:
        print(f"   ⚠️ WARNING: Rule fired but text mismatch.")
        print(f"   Expected keyword: '{expected_outcome_snippet}'")

    print("-" * 60)