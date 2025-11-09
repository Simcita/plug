import json
from typing import List, Dict

class FormulaConstructor:
    """Constructs the φ_Q formula for Turing machine states."""
    
    @staticmethod
    def create_state_exclusive_term(k: int, state_count: int) -> str:
        """Creates the term Q_k(x) ∧ ⋀_{j≠k}¬Q_j(x) for state k."""
        main_term = f"Q[{k}](x)"
        if state_count == 1:
            return main_term
            
        neg_terms = [f"!(Q[{j}](x))" for j in range(state_count) if j != k]
        return f"&({main_term},{FormulaConstructor.nested_conjunction(neg_terms)})"
    
    @staticmethod
    def nested_conjunction(terms: List[str]) -> str:
        """Creates a left-associative conjunction of terms."""
        if not terms:
            return ""
        result = terms[0]
        for term in terms[1:]:
            result = f"&({result},{term})"
        return result
    
    @staticmethod
    def nested_disjunction(terms: List[str]) -> str:
        """Creates a left-associative disjunction of terms."""
        if not terms:
            return ""
        result = terms[0]
        for term in terms[1:]:
            result = f"|({result},{term})"
        return result
    
    @staticmethod
    def construct_phi_Q(tm: Dict) -> str:
        """Constructs the φ_Q formula for the Turing machine."""
        states = tm["states"]
        state_count = len(states)
        
        state_terms = [
            FormulaConstructor.create_state_exclusive_term(k, state_count)
            for k in range(state_count)
        ]
        
        disjunction = FormulaConstructor.nested_disjunction(state_terms)
        return f"@x({disjunction})"

class InputProcessor:
    """Handles input processing and error handling."""
    
    @staticmethod
    def process():
        """Processes input and prints the result."""
        try:
            machine = json.loads(input().strip())
            print(FormulaConstructor.construct_phi_Q(machine))
        except json.JSONDecodeError:
            print("Error: Invalid JSON")
        except KeyError as e:
            print(f"Error: Missing key {e}")
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    InputProcessor.process()