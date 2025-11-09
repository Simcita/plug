import re
from typing import Dict, List, Set, Tuple

class SignatureExtractor:
    """Extracts signature components from FOL expressions."""
    
    def __init__(self):
        self.predicates: Set[str] = set()
        self.functions: Set[str] = set()
        self.constants: Set[str] = set()
        self.variables: Set[str] = set()
        
        # Compiled regex patterns for better performance
        self.quantifier_pattern = re.compile(r'^([@#])([a-z]+(?:\[\d+\])?)\((.+)\)$')
        self.negation_pattern = re.compile(r'^!\((.+)\)$')
        self.connective_pattern = re.compile(r'^([&|>])\((.+)\)$')
        self.equality_pattern = re.compile(r'^=\((.+)\)$')
        self.predicate_pattern = re.compile(r'^([A-Z]+(?:\[\d+\])?)\((.+)\)$')
        self.zero_arity_predicate_pattern = re.compile(r'^[A-Z]+(?:\[\d+\])?$')
        self.function_pattern = re.compile(r'^([a-z]+(?:\[\d+\])?)\((.+)\)$')
        self.constant_pattern = re.compile(r'^(?<!\[)\d+(?!\])$')
        self.variable_pattern = re.compile(r'^[a-z]+(?:\[\d+\])?$')

    def extract(self, expression: str) -> Dict[str, List[str]]:
        """Main method to extract signature from expression."""
        self._reset_sets()
        self._process_expression(expression.strip())
        
        return {
            "predicates": sorted(self.predicates),
            "functions": sorted(self.functions),
            "constants": sorted(self.constants),
            "variables": sorted(self.variables)
        }

    def _reset_sets(self) -> None:
        """Reset all collected sets."""
        self.predicates.clear()
        self.functions.clear()
        self.constants.clear()
        self.variables.clear()

    def _process_expression(self, expr: str) -> None:
        """Process any FOL expression recursively."""
        # Try different expression patterns in order of complexity
        if self._process_quantifier(expr):
            return
        if self._process_negation(expr):
            return
        if self._process_connective(expr):
            return
        if self._process_equality(expr):
            return
        if self._process_predicate(expr):
            return
        if self._process_zero_arity_predicate(expr):
            return
        
        # If none matched, treat as term
        self._process_term(expr)

    def _process_quantifier(self, expr: str) -> bool:
        """Handle quantifier expressions (@x(F) or #x(F))."""
        if match := self.quantifier_pattern.match(expr):
            quant, var, body = match.groups()
            self.variables.add(var)
            self._process_expression(body)
            return True
        return False

    def _process_negation(self, expr: str) -> bool:
        """Handle negation expressions (!(F))."""
        if match := self.negation_pattern.match(expr):
            self._process_expression(match.group(1))
            return True
        return False

    def _process_connective(self, expr: str) -> bool:
        """Handle connective expressions (&(), |(), >())."""
        if match := self.connective_pattern.match(expr):
            args = self._split_arguments(match.group(2))
            for arg in args:
                self._process_expression(arg)
            return True
        return False

    def _process_equality(self, expr: str) -> bool:
        """Handle equality expressions (=(t1, t2))."""
        if match := self.equality_pattern.match(expr):
            args = self._split_arguments(match.group(1))
            for arg in args:
                self._process_term(arg)
            return True
        return False

    def _process_predicate(self, expr: str) -> bool:
        """Handle predicates with arguments (P(...))."""
        if match := self.predicate_pattern.match(expr):
            pred = match.group(1)
            self.predicates.add(pred)
            args = self._split_arguments(match.group(2))
            for arg in args:
                self._process_term(arg)
            return True
        return False

    def _process_zero_arity_predicate(self, expr: str) -> bool:
        """Handle zero-arity predicates (P or P[1])."""
        if match := self.zero_arity_predicate_pattern.match(expr):
            self.predicates.add(expr)
            return True
        return False

    def _process_term(self, term: str) -> None:
        """Process a term (constant, variable, or function application)."""
        term = term.strip()
        
        if self.constant_pattern.match(term):
            self.constants.add(term)
        elif self.variable_pattern.match(term):
            self.variables.add(term)
        elif match := self.function_pattern.match(term):
            func = match.group(1)
            self.functions.add(func)
            args = self._split_arguments(match.group(2))
            for arg in args:
                self._process_term(arg)

    def _split_arguments(self, arg_str: str) -> List[str]:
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
    extractor = SignatureExtractor()
    user_input = input().strip()
    signature = extractor.extract(user_input)
    
    print("predicates:", signature["predicates"])
    print("functions:", signature["functions"])
    print("constants:", signature["constants"])
    print("variables:", signature["variables"])

if __name__ == "__main__":
    main()