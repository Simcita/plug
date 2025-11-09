import re
from typing import List, Optional, Tuple

class NNFConverter:
    """Converts logical expressions to Negation Normal Form."""
    
    def __init__(self):
        # Precompile regex patterns for better performance
        self.double_neg_pattern = re.compile(r'^!\((!.*)\)$')
        self.neg_implication_pattern = re.compile(r'^!\(>\((.+)\)\)$')
        self.implication_pattern = re.compile(r'^>\((.+)\)$')
        self.neg_disjunction_pattern = re.compile(r'^!\(\|\((.+)\)\)$')
        self.neg_conjunction_pattern = re.compile(r'^!\(&\((.+)\)\)$')
        self.neg_universal_pattern = re.compile(r'^!\(@([a-z]+(?:\[\d+\])?)\((.+)\)\)$')
        self.neg_existential_pattern = re.compile(r'^!#([a-z]+(?:\[\d+\])?)\((.+)\)$')
        self.simple_negation_pattern = re.compile(r'^!\((.+)\)$')
        self.quantifier_pattern = re.compile(r'^([@#])([a-z]+(?:\[\d+\])?)\((.+)\)$')
        self.operator_pattern = re.compile(r'^([&|=])\(')

    def to_nnf(self, expr: str) -> str:
        """Main method to convert expression to NNF."""
        expr = expr.strip()
        
        # Remove redundant outer parentheses
        expr = self._remove_redundant_parens(expr)
        
        # Apply NNF transformation rules
        return self._apply_nnf_rules(expr)

    def _remove_redundant_parens(self, expr: str) -> str:
        """Remove unnecessary outer parentheses."""
        while expr.startswith('(') and expr.endswith(')'):
            expr = expr[1:-1].strip()
        return expr

    def _apply_nnf_rules(self, expr: str) -> str:
        """Apply NNF transformation rules recursively."""
        # Try each transformation rule in order
        if result := self._handle_double_negation(expr):
            return result
        if result := self._handle_negated_implication(expr):
            return result
        if result := self._handle_implication(expr):
            return result
        if result := self._handle_negated_disjunction(expr):
            return result
        if result := self._handle_negated_conjunction(expr):
            return result
        if result := self._handle_negated_quantifier(expr):
            return result
        if result := self._handle_simple_negation(expr):
            return result
        if result := self._handle_quantifiers(expr):
            return result
        if result := self._handle_operators(expr):
            return result
        
        # Base case: atomic expression
        return expr

    def _handle_double_negation(self, expr: str) -> Optional[str]:
        """Handle !!A → A."""
        if match := self.double_neg_pattern.match(expr):
            inner = match.group(1)
            return self.to_nnf(inner[1:])  # Remove one !
        return None

    def _handle_negated_implication(self, expr: str) -> Optional[str]:
        """Handle !(A > B) → A ∧ ¬B."""
        if match := self.neg_implication_pattern.match(expr):
            args = self._split_args(match.group(1))
            a, b = args[0], args[1]
            return f'&({self.to_nnf(a)},{self.to_nnf(f"!({b})")})'
        return None

    def _handle_implication(self, expr: str) -> Optional[str]:
        """Handle A > B → ¬A ∨ B."""
        if match := self.implication_pattern.match(expr):
            args = self._split_args(match.group(1))
            a, b = args[0], args[1]
            return f'|({self.to_nnf(f"!({a})")},{self.to_nnf(b)})'
        return None

    def _handle_negated_disjunction(self, expr: str) -> Optional[str]:
        """Handle !(A ∨ B) → ¬A ∧ ¬B."""
        if match := self.neg_disjunction_pattern.match(expr):
            args = self._split_args(match.group(1))
            negated_args = [f"!({arg})" for arg in args]
            return f'&({",".join(self.to_nnf(arg) for arg in negated_args)})'
        return None

    def _handle_negated_conjunction(self, expr: str) -> Optional[str]:
        """Handle !(A ∧ B) → ¬A ∨ ¬B."""
        if match := self.neg_conjunction_pattern.match(expr):
            args = self._split_args(match.group(1))
            negated_args = [f"!({arg})" for arg in args]
            return f'|({",".join(self.to_nnf(arg) for arg in negated_args)})'
        return None

    def _handle_negated_quantifier(self, expr: str) -> Optional[str]:
        """Handle negated quantifiers."""
        # !∀x.A → ∃x.¬A
        if match := self.neg_universal_pattern.match(expr):
            var, body = match.group(1), match.group(2)
            return f'#{var}({self.to_nnf(f"!({body})")})'
        
        # !∃x.A → ∀x.¬A
        if match := self.neg_existential_pattern.match(expr):
            var, body = match.group(1), match.group(2)
            return f'@{var}({self.to_nnf(f"!({body})")})'
        
        return None

    def _handle_simple_negation(self, expr: str) -> Optional[str]:
        """Handle simple negation (¬A)."""
        if match := self.simple_negation_pattern.match(expr):
            inner = match.group(1)
            return f'!({self.to_nnf(inner)})'
        return None

    def _handle_quantifiers(self, expr: str) -> Optional[str]:
        """Handle quantifiers (∀, ∃)."""
        if match := self.quantifier_pattern.match(expr):
            quant, var, body = expr[0], match.group(1), match.group(2)
            return f'{quant}{var}({self.to_nnf(body)})'
        return None

    def _handle_operators(self, expr: str) -> Optional[str]:
        """Handle operators (&, |, =)."""
        if match := self.operator_pattern.match(expr):
            op = match.group(1)
            args_str = expr[2:-1]  # Remove operator and outer parens
            args = self._split_args(args_str)
            return f'{op}({",".join(self.to_nnf(arg) for arg in args)})'
        return None

    def _split_args(self, arg_str: str) -> List[str]:
        """Split arguments while respecting nested parentheses."""
        args = []
        current = []
        depth = 0
        
        for char in arg_str:
            if char in '([{':
                depth += 1
            elif char in ')]}':
                depth -= 1
            
            if char == ',' and depth == 0:
                args.append(''.join(current).strip())
                current = []
            else:
                current.append(char)
        
        if current:
            args.append(''.join(current).strip())
        return args

def main():
    converter = NNFConverter()
    user_input = input().strip()
    # Remove all whitespace (consistent with original)
    user_input = re.sub(r'\s+', '', user_input)
    nnf_result = converter.to_nnf(user_input)
    print(nnf_result)

if __name__ == "__main__":
    main()