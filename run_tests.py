# run_tests.py

# Import the test modules from the 'tests' folder
from tests import test_diesel, test_petrol, test_drivetrain, test_specs

if __name__ == "__main__":
    print("\n🏎️  BMW F10 MASTER TECH - DIAGNOSTIC PROTOCOL  🏎️")
    print("=" * 60)

    # Execute each module's 'run()' function
    test_diesel.run()
    test_petrol.run()
    test_drivetrain.run()
    test_specs.run()
    

    print("\n" + "=" * 60)
    print("✅ ALL TEST MODULES EXECUTED")