import json
from typing import List, Dict

class FormulaBuilder:
    """Builds logical formulas for Turing machine configurations."""
    
    @staticmethod
    def build_symbol_exclusivity(alphabet_size: int) -> str:
        """Constructs the formula ∀x∀y(⋁_k(S_k(x,y) ∧ ⋀_{j≠k}¬S_j(x,y))"""
        symbol_terms = []
        
        for k in range(alphabet_size):
            # Create the term for symbol k
            term = FormulaBuilder._create_symbol_term(k, alphabet_size)
            symbol_terms.append(term)
        
        # Combine all symbol terms with disjunction
        disjunction = FormulaBuilder._nest_operators(symbol_terms, "|")
        return f"@x(@y({disjunction}))"
    
    @staticmethod
    def _create_symbol_term(k: int, alphabet_size: int) -> str:
        """Creates S_k(x,y) ∧ ⋀_{j≠k}¬S_j(x,y) for symbol k."""
        main_term = f"S[{k}](x,y)"
        
        if alphabet_size == 1:
            return main_term
            
        neg_terms = [f"!(S[{j}](x,y))" 
                    for j in range(alphabet_size) 
                    if j != k]
        
        if neg_terms:
            return f"&({main_term},{FormulaBuilder._nest_operators(neg_terms, '&')})"
        return main_term
    
    @staticmethod
    def _nest_operators(terms: List[str], operator: str) -> str:
        """Creates left-associative nested operations (either & or |)."""
        if not terms:
            return ""
            
        result = terms[0]
        for term in terms[1:]:
            result = f"{operator}({result},{term})"
        return result

class TuringMachineProcessor:
    """Processes Turing machine input and constructs formulas."""
    
    @staticmethod
    def process_input():
        """Handles input processing and formula construction."""
        try:
            machine = json.loads(input().strip())
            alphabet_size = len(machine["alphabet"])
            formula = FormulaBuilder.build_symbol_exclusivity(alphabet_size)
            print(formula)
        except json.JSONDecodeError:
            print("Error: Invalid JSON")
        except KeyError as e:
            print(f"Error: Missing key {e}")
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    TuringMachineProcessor.process_input()