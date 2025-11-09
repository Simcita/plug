import json

def construct_phi_delta(tm):
    # Get the alphabet (symbols) from the Turing Machine
    alphabet = tm["alphabet"]
    alphabet_size = len(alphabet)
    
    # For each symbol k, create (S_k(x,y) ∧ ⋀_{j≠k}¬S_j(x,y))
    symbol_terms = []
    for k in range(alphabet_size):
        # Create conjunction of negations for j ≠ k
        negations = [f"!(S[{j}](x,y))" for j in range(alphabet_size) if j != k]
        conjunction = f"S[{k}](x,y)"
        if negations:
            conjunction = f"&({conjunction},{create_nested_conj(negations)})"
        
        symbol_terms.append(conjunction)
    
    # Create left-associative disjunction of all symbol terms
    formula = create_nested_disj(symbol_terms)
    return f"@x(@y({formula}))"  # ∀x∀y encoded as @x@y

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
        print(construct_phi_delta(machine))
    except json.JSONDecodeError:
        print("Error: Invalid JSON")
    except KeyError as e:
        print(f"Error: Missing key {e}")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    process_input()