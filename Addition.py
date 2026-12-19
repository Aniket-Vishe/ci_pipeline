import unittest

# Step 1: Addition function
def add(a, b):
    return a + b


# Step 2: Automated test cases
class TestAddition(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(add(10, 20), 30)

    def test_negative_numbers(self):
        self.assertEqual(add(-5, -5), -10)

    def test_zero(self):
        self.assertEqual(add(10, 0), 10)


# Step 3: Execute automated tests
if __name__ == "__main__":

    print("Starting Python CI Testing Pipeline...")

    print("\nStep 1: Running Addition Program")
    print("Addition Result:", add(10, 20))

    print("\nStep 2: Running Automated Tests")

    unittest.main(verbosity=2)