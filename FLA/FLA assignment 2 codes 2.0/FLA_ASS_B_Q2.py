import json

def construct_phi_Q(tm):
    states = tm["states"]
    state_count = len(states)
    
    # For each state k, create (Q_k(x) ∧ ⋀_{j≠k}¬Q_j(x))
    state_terms = []
    for k in range(state_count):
        # Create conjunction of negations for j ≠ k
        negations = [f"!(Q[{j}](x))" for j in range(state_count) if j != k]
        conjunction = f"Q[{k}](x)"
        if negations:
            conjunction = f"&({conjunction},{create_nested_conj(negations)})"
        
        state_terms.append(conjunction)
    
    # Create left-associative disjunction of all state terms
    formula = create_nested_disj(state_terms)
    return f"@x({formula})"  # ∀x encoded as @x

def create_nested_conj(terms):
    if not terms:
        return ""
    current = terms[0]
    for term in terms[1:]:
        current = f"&({current},{term})"
    return current

def create_nested_disj(terms):
    if not terms:
        return ""
    current = terms[0]
    for term in terms[1:]:
        current = f"|({current},{term})"
    return current

def process_input():
    try:
        machine = json.loads(input().strip())
        print(construct_phi_Q(machine))
    except json.JSONDecodeError:
        print("Error: Invalid JSON")
    except KeyError as e:
        print(f"Error: Missing key {e}")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    process_input()