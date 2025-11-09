import json
from typing import List, Dict, Tuple

class TransitionFormulaBuilder:
    def __init__(self, tm: Dict):
        self.transitions = tm["transitions"]
        self.alphabet_size = len(tm["alphabet"])

    def build_phi_delta(self) -> str:
        phi_I_list = []
        for transition in self.transitions:
            phi_I = self._build_transition_formula(transition)
            phi_I_list.append(phi_I)
        return self._build_conjunction(phi_I_list)

    def _build_transition_formula(self, transition: Tuple) -> str:
        current_state, read_symbol, next_state, write_symbol, direction = transition
        antecedent = self._build_antecedent(current_state, read_symbol)
        consequent = self._build_consequent(next_state, write_symbol, direction)
        implication = f">({antecedent},{consequent})"
        return f"@x(@y({implication}))"

    def _build_antecedent(self, current_state: int, read_symbol: int) -> str:
        parts = [
            f"Q[{current_state}](x)",
            "C(x,y)",
            f"S[{read_symbol}](x,y)"
        ]
        return self._build_conjunction(parts)

    def _build_consequent(self, next_state: int, write_symbol: int, direction: int) -> str:
        if direction == -1:
            return self._build_left_consequent(next_state, write_symbol)
        else:
            return self._build_right_consequent(next_state, write_symbol)

    def _build_left_consequent(self, next_state: int, write_symbol: int) -> str:
        main_parts = [
            f"Q[{next_state}](s(x))",
            "#v(&(=(s(v),y),C(s(x),v)))",
            f"S[{write_symbol}](s(x),y)"
        ]
        main_conjunction = self._build_conjunction(main_parts)
        preservation = self._build_preservation_formula()
        return f"&({main_conjunction},{preservation})"

    def _build_right_consequent(self, next_state: int, write_symbol: int) -> str:
        main_parts = [
            f"Q[{next_state}](s(x))",
            "C(s(x),s(y))",
            f"S[{write_symbol}](s(x),y)"
        ]
        main_conjunction = self._build_conjunction(main_parts)
        preservation = self._build_preservation_formula()
        return f"&({main_conjunction},{preservation})"

    def _build_preservation_formula(self) -> str:
        implications = []
        for k in range(self.alphabet_size):
            implications.append(f">(S[{k}](x,z),S[{k}](s(x),z))")
        implication_conjunction = self._build_conjunction(implications)
        implication = f">(!(=(z,y)),{implication_conjunction})"
        return f"@z({implication})"

    @staticmethod
    def _build_conjunction(formulas: List[str]) -> str:
        if not formulas:
            return ""
        if len(formulas) == 1:
            return formulas[0]
        result = formulas[0]
        for formula in formulas[1:]:
            result = f"&({result},{formula})"
        return result

class TuringMachineProcessor:
    @staticmethod
    def process():
        try:
            tm = json.loads(input().strip())
            builder = TransitionFormulaBuilder(tm)
            print(builder.build_phi_delta())
        except json.JSONDecodeError:
            print("Error: Invalid JSON")
        except KeyError as e:
            print(f"Error: Missing key {e}")
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    TuringMachineProcessor.process()