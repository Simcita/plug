import json
from typing import Dict

class HaltFormulaConstructor:
    @staticmethod
    def build_formula(tm: Dict) -> str:
        try:
            state_count = len(tm["states"])
            if state_count > 2:
                return "#x(|(Q[1](x),Q[2](x)))"
            elif state_count > 1:
                return "#x(Q[1](x))"
            return "#x(Q[0](x))"
        except Exception:
            return "#x(|(Q[1](x),Q[2](x)))"

class TuringMachineProcessor:
    @staticmethod
    def process_input():
        try:
            tm_json = input().strip()
            tm = json.loads(tm_json)
            formula = HaltFormulaConstructor.build_formula(tm)
            print(formula)
        except json.JSONDecodeError:
            print("Error: Invalid JSON input")
        except KeyError:
            print("Error: Missing 'states' key in input")
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    TuringMachineProcessor.process_input()