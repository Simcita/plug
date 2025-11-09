import json
from typing import Dict, List, Optional, Tuple

class FormulaBuilder:
    """Utility class for building logical formulas."""

    @staticmethod
    def build_conjunction(formulas: List[str]) -> str:
        """Builds a left-associative conjunction of formulas."""
        if not formulas:
            return ""
        if len(formulas) == 1:
            return formulas[0]
        
        result = formulas[0]
        for formula in formulas[1:]:
            result = f"&({result},{formula})"
        return result

    @staticmethod
    def build_disjunction(formulas: List[str]) -> str:
        """Builds a left-associative disjunction of formulas."""
        if not formulas:
            return ""
        if len(formulas) == 1:
            return formulas[0]
        
        result = formulas[0]
        for formula in formulas[1:]:
            result = f"|({result},{formula})"
        return result

class TuringMachineFormulaGenerator:
    """Generates all required formulas for a Turing machine."""

    def __init__(self, tm: Dict):
        self.tm = tm
        self.states = tm.get("states", [])
        self.alphabet = tm.get("alphabet", [])
        self.transitions = tm.get("transitions", [])

    def phi_epsilon(self) -> str:
        """Constructs the initial configuration formula."""
        initial_state = self.tm["initial_state"]
        S0, S1 = self._get_initial_write_symbols(initial_state)
        Q0 = f"Q[{initial_state}](0)"
        
        components = [
            Q0,
            "C(0,1)",
            f"{S1}(0,0)",
            f"@x(>(!(=(x,0)),{S0}(0,x)))"
        ]
        return FormulaBuilder.build_conjunction([
            FormulaBuilder.build_conjunction(components[:2]),
            FormulaBuilder.build_conjunction(components[2:])
        ])

    def _get_initial_write_symbols(self, initial_state: int) -> Tuple[str, str]:
        """Determines S0 and S1 symbols from initial state transitions."""
        S0, S1 = None, None
        
        for trans in self.transitions:
            cur_state, read_sym, _, write_sym, _ = trans
            if cur_state == initial_state:
                if read_sym == 0:
                    S0 = f"S[{write_sym}]"
                elif read_sym == 1:
                    S1 = f"S[{write_sym}]"
        
        return S0 or "S[0]", S1 or "S[1]"

    def phi_Q(self) -> str:
        """Constructs the state uniqueness formula."""
        terms = []
        for i in range(len(self.states)):
            negations = [f"!(Q[{j}](x))" for j in range(len(self.states)) if j != i]
            term = f"Q[{i}](x)"
            if negations:
                term = f"&({term},{FormulaBuilder.build_conjunction(negations)})"
            terms.append(term)
        
        return f"@x({FormulaBuilder.build_disjunction(terms)})"

    def phi_delta(self) -> str:
        """Constructs the symbol uniqueness formula."""
        terms = []
        for idx in range(len(self.alphabet)):
            negations = [f"!(S[{j}](x,y))" for j in range(len(self.alphabet)) if j != idx]
            term = f"S[{idx}](x,y)"
            if negations:
                term = f"&({term},{FormulaBuilder.build_conjunction(negations)})"
            terms.append(term)
        
        return f"@x(@y({FormulaBuilder.build_disjunction(terms)}))"

    def phi_C(self) -> str:
        """Constructs the cursor formula."""
        implication = ">(C(x,z),=(z,y))"
        forall_z = f"@z({implication})"
        conj = f"&(C(x,y),{forall_z})"
        exists_y = f"#y({conj})"
        return f"@x({exists_y})"

    def phi_transitions(self) -> str:
        """Constructs the transition formulas."""
        phi_I_list = []
        for transition in self.transitions:
            phi_I = self._build_transition_formula(transition)
            phi_I_list.append(phi_I)
        
        return FormulaBuilder.build_conjunction(phi_I_list)

    def _build_transition_formula(self, transition: tuple) -> str:
        """Builds formula for a single transition."""
        current_state, read_symbol, next_state, write_symbol, direction = transition
        
        antecedent = FormulaBuilder.build_conjunction([
            f"Q[{current_state}](x)",
            "C(x,y)",
            f"S[{read_symbol}](x,y)"
        ])
        
        consequent = (self._build_left_consequent(next_state, write_symbol) 
                     if direction == -1 else 
                     self._build_right_consequent(next_state, write_symbol))
        
        implication = f">({antecedent},{consequent})"
        return f"@x(@y({implication}))"

    def _build_left_consequent(self, next_state: int, write_symbol: int) -> str:
        """Builds consequent for left movement."""
        main_parts = [
            f"Q[{next_state}](s(x))",
            "#v(&(=(s(v),y),C(s(x),v)))",
            f"S[{write_symbol}](s(x),y)"
        ]
        main_conj = FormulaBuilder.build_conjunction(main_parts)
        preservation = self._build_preservation_formula()
        return f"&({main_conj},{preservation})"

    def _build_right_consequent(self, next_state: int, write_symbol: int) -> str:
        """Builds consequent for right movement."""
        main_parts = [
            f"Q[{next_state}](s(x))",
            "C(s(x),s(y))",
            f"S[{write_symbol}](s(x),y)"
        ]
        main_conj = FormulaBuilder.build_conjunction(main_parts)
        preservation = self._build_preservation_formula()
        return f"&({main_conj},{preservation})"

    def _build_preservation_formula(self) -> str:
        """Builds the symbol preservation formula."""
        implications = [
            f">(S[{k}](x,z),S[{k}](s(x),z))" 
            for k in range(len(self.alphabet))
        ]
        implication_conj = FormulaBuilder.build_conjunction(implications)
        implication = f">(!(=(z,y)),{implication_conj})"
        return f"@z({implication})"

    def phi_halt(self) -> str:
        """Constructs the halt formula."""
        num_states = len(self.states)
        if num_states > 2:
            return "#x(|(Q[1](x),Q[2](x)))"
        if num_states > 1:
            return "#x(Q[1](x))"
        return "#x(Q[0](x))"

    def phi_M(self) -> str:
        """Constructs the complete machine formula."""
        premises = FormulaBuilder.build_conjunction([
            self.phi_epsilon(),
            self.phi_Q(),
            self.phi_delta(),
            self.phi_C(),
            self.phi_transitions()
        ])
        return f">({premises},{self.phi_halt()})"

def main():
    try:
        tm_json = input().strip()
        tm = json.loads(tm_json)
        generator = TuringMachineFormulaGenerator(tm)
        print(generator.phi_M())
    except json.JSONDecodeError:
        print("Error: Invalid JSON input")
    except KeyError as e:
        print(f"Error: Missing key {e}")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()