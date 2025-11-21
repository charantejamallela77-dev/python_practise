def demonstrate_arithmetic_operators():
    
    a = 15
    b = 7

    print("\n--- Arithmetic Operators ---")
    print(f"a + b = {a + b}")  
    print(f"a - b = {a - b}")  
    print(f"a * b = {a * b}")  
    print(f"a / b = {a / b}")  
    print(f"a // b = {a // b}") 
    print(f"a % b = {a % b}")  
    print(f"a ** b = {a ** b}") 


def demonstrate_comparison_operators():
    
    a = 15
    b = 7

    print("\n--- Comparison Operators ---")
    print(f"a == b: {a == b}")  
    print(f"a != b: {a != b}")  
    print(f"a > b: {a > b}")   
    print(f"a < b: {a < b}")   
    print(f"a >= b: {a >= b}")  
    print(f"a <= b: {a <= b}")  


def demonstrate_logical_operators():
    
    x = True
    y = False

    print("\n--- Logical Operators ---")
    print(f"x and y: {x and y}") 
    print(f"x or y: {x or y}")    
    print(f"not x: {not x}")      


def demonstrate_assignment_operators():
    
    c = 5

    print("\n--- Assignment Operators ---")
    print(f"Initial value of c: {c}")
    c += 3
    print(f"c += 3: {c}")  
    c -= 2
    print(f"c -= 2: {c}")  
    c *= 4
    print(f"c *= 4: {c}")  
    c /= 2
    print(f"c /= 2: {c}")  


def demonstrate_identity_operators():
    """Demonstrates identity operators."""
    d = [1, 2, 3]
    e = d
    f = [1, 2, 3]

    print("\n--- Identity Operators ---")
    print(f"d is e: {d is e}")  
    print(f"d is not f: {d is not f}") 


def demonstrate_membership_operators():
    numbers = [1, 2, 3, 4, 5]

    print("\n--- Membership Operators ---")
    print(f"3 in numbers: {3 in numbers}")  
    print(f"6 not in numbers: {6 not in numbers}") 

def main():
    print("--- Demonstrating Operators ---")
    demonstrate_arithmetic_operators()
    demonstrate_comparison_operators()
    demonstrate_logical_operators()
    demonstrate_assignment_operators()
    demonstrate_identity_operators()
    demonstrate_membership_operators()


if __name__ == "__main__":
    main()