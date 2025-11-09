import json

def construct_phi_C(tm):
    # φC := ∀x(∃y(C(x, y) ∧ (∀z(C(x, z) → (z = y)))))
    
    # Create the inner implication: C(x, z) → (z = y)
    implication = ">(C(x,z),=(z,y))"
    
    # Add the universal quantifier for z: ∀z(C(x, z) → (z = y))
    universal_z = f"@z({implication})"
    
    # Create the conjunction: C(x, y) ∧ (∀z(C(x, z) → (z = y)))
    conjunction = f"&(C(x,y),{universal_z})"
    
    # Add the existential quantifier for y: ∃y(C(x, y) ∧ (∀z(C(x, z) → (z = y))))
    existential_y = f"#y({conjunction})"
    
    # Add the universal quantifier for x: ∀x(∃y(C(x, y) ∧ (∀z(C(x, z) → (z = y)))))
    final_formula = f"@x({existential_y})"
    
    return final_formula

def process_input():
    try:
        machine = json.loads(input().strip())
        print(construct_phi_C(machine))
    except json.JSONDecodeError:
        print("Error: Invalid JSON")
    except KeyError as e:
        print(f"Error: Missing key {e}")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    process_input()