import json

def build_phi_delta(tm):
    transitions = tm["transitions"]
    alphabet_size = len(tm["alphabet"])
    
    phi_I_list = []
    
    for transition in transitions:
        current_state, read_symbol, next_state, write_symbol, direction = transition
        
        # Build the antecedent: (Q_i(x) ∧ C(x,y)) ∧ S_m(x,y)
        antecedent_parts = [
            f"Q[{current_state}](x)",
            "C(x,y)",
            f"S[{read_symbol}](x,y)"
        ]
        antecedent = build_conjunction(antecedent_parts)
        
        # Build the consequent based on direction
        if direction == -1:  # LEFT
            consequent = build_left_consequent(next_state, write_symbol, alphabet_size)
        else:  # RIGHT (direction == 1)
            consequent = build_right_consequent(next_state, write_symbol, alphabet_size)
        
        # Build the implication: antecedent → consequent
        implication = f">({antecedent},{consequent})"
        
        # Wrap with quantifiers: ∀x(∀y(...))
        phi_I = f"@x(@y({implication}))"
        phi_I_list.append(phi_I)
    
    # Conjoin all φ_I formulas
    return build_conjunction(phi_I_list)

def build_left_consequent(next_state, write_symbol, alphabet_size):
    # Q_j(s(x)) ∧ ∃v((s(v) = y) ∧ C(s(x),v)) ∧ S_l(s(x),y)
    main_parts = [
        f"Q[{next_state}](s(x))",
        "#v(&(=(s(v),y),C(s(x),v)))",
        f"S[{write_symbol}](s(x),y)"
    ]
    main_conjunction = build_conjunction(main_parts)
    
    # ∀z((¬(z = y)) → (⋀_{k=0}^{|Δ|-1}(S_k(x,z) → S_k(s(x),z))))
    preservation_implications = []
    for k in range(alphabet_size):
        preservation_implications.append(f">(S[{k}](x,z),S[{k}](s(x),z))")
    
    preservation_conjunction = build_conjunction(preservation_implications)
    preservation_implication = f">(!(=(z,y)),{preservation_conjunction})"
    preservation_forall = f"@z({preservation_implication})"
    
    # Combine main conjunction with preservation
    return f"&({main_conjunction},{preservation_forall})"

def build_right_consequent(next_state, write_symbol, alphabet_size):
    # Q_j(s(x)) ∧ C(s(x),s(y)) ∧ S_l(s(x),y)
    main_parts = [
        f"Q[{next_state}](s(x))",
        "C(s(x),s(y))",
        f"S[{write_symbol}](s(x),y)"
    ]
    main_conjunction = build_conjunction(main_parts)
    
    # ∀z((¬(z = y)) → (⋀_{k=0}^{|Δ|-1}(S_k(x,z) → S_k(s(x),z))))
    preservation_implications = []
    for k in range(alphabet_size):
        preservation_implications.append(f">(S[{k}](x,z),S[{k}](s(x),z))")
    
    preservation_conjunction = build_conjunction(preservation_implications)
    preservation_implication = f">(!(=(z,y)),{preservation_conjunction})"
    preservation_forall = f"@z({preservation_implication})"
    
    # Combine main conjunction with preservation
    return f"&({main_conjunction},{preservation_forall})"

def build_conjunction(formulas):
    if not formulas:
        return ""
    if len(formulas) == 1:
        return formulas[0]
    
    result = formulas[0]
    for formula in formulas[1:]:
        result = f"&({result},{formula})"
    return result

# Read input and process
tm = json.loads(input().strip())
print(build_phi_delta(tm))