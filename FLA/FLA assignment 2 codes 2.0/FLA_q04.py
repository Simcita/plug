import json
from typing import Dict

class PhiCConstructor:
    @staticmethod
    def build_formula() -> str:
        implication = PhiCConstructor._build_implication()
        universal_z = PhiCConstructor._build_universal_z(implication)
        conjunction = PhiCConstructor._build_conjunction(universal_z)
        existential_y = PhiCConstructor._build_existential_y(conjunction)
        return PhiCConstructor._build_universal_x(existential_y)

    @staticmethod
    def _build_implication() -> str:
        return ">(C(x,z),=(z,y))"

    @staticmethod
    def _build_universal_z(implication: str) -> str:
        return f"@z({implication})"

    @staticmethod
    def _build_conjunction(universal_z: str) -> str:
        return f"&(C(x,y),{universal_z})"

    @staticmethod
    def _build_existential_y(conjunction: str) -> str:
        return f"#y({conjunction})"

    @staticmethod
    def _build_universal_x(existential_y: str) -> str:
        return f"@x({existential_y})"

class InputProcessor:
    @staticmethod
    def process():
        try:
            _ = json.loads(input().strip())
            print(PhiCConstructor.build_formula())
        except json.JSONDecodeError:
            print("Error: Invalid JSON")
        except KeyError as e:
            print(f"Error: Missing key {e}")
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    InputProcessor.process()