import re
from typing import List, Tuple, Optional

class TermChecker:
    CONSTANT_PATTERN = r'^(?<!\[)\d+(?!\])$'
    VARIABLE_PATTERN = r'^[a-z]+(?:\[\d+\])?$'
    FUNCTION_PATTERN = r'^[a-z]+(?:\[\d+\])?\((.+)\)$'
    
    @classmethod
    def is_constant(cls, s: str) -> bool:
        return bool(re.fullmatch(cls.CONSTANT_PATTERN, s))
    
    @classmethod
    def is_variable(cls, s: str) -> bool:
        return bool(re.fullmatch(cls.VARIABLE_PATTERN, s))
    
    @classmethod
    def split_arguments(cls, arg_str: str) -> List[str]:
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
    
    @classmethod
    def is_term(cls, expr: str) -> bool:
        expr = expr.strip()
        if cls.is_constant(expr) or cls.is_variable(expr):
            return True
        
        if match := re.fullmatch(cls.FUNCTION_PATTERN, expr):
            args = cls.split_arguments(match.group(1))
            return all(cls.is_term(arg) for arg in args)
        
        return False

class FormulaChecker:
    PREDICATE_PATTERN = r'^[A-Z]+(?:\[\d+\])?\((.+)\)$'
    
    @staticmethod
    def parse_quantifier(expr: str) -> Optional[Tuple[str, str]]:
        if expr[0] in ('@', '#'):
            match = re.match(r'^([@#])([a-z]+(?:\[\d+\])?)\((.+)\)$', expr)
            if match:
                return match.group(1), match.group(2), match.group(3)
        return None
    
    @classmethod
    def is_formula(cls, expr: str) -> bool:
        expr = expr.strip()
        if not expr:
            return False
        
        if quant := cls.parse_quantifier(expr):
            _, var, body = quant
            return TermChecker.is_variable(var) and cls.is_formula(body)
        
        if expr.startswith('!'):
            return (match := re.match(r'^!\((.+)\)$', expr)) and cls.is_formula(match.group(1))
        
        if match := re.match(r'^([&|>])\((.+)\)$', expr):
            args = TermChecker.split_arguments(match.group(2))
            return len(args) >= 2 and all(cls.is_formula(arg) for arg in args)
        
        if expr.startswith('='):
            args = TermChecker.split_arguments(expr[2:-1])
            return len(args) == 2 and all(TermChecker.is_term(arg) for arg in args)
        
        if match := re.fullmatch(cls.PREDICATE_PATTERN, expr):
            args = TermChecker.split_arguments(match.group(1))
            return all(TermChecker.is_term(arg) for arg in args)
        
        return bool(re.fullmatch(r'^[A-Z]+(?:\[\d+\])?$', expr))

class InputClassifier:
    FO_SYMBOLS = {'=', '&', '|', '!', '>', '@', '#'}
    
    @classmethod
    def classify(cls, s: str) -> str:
        s = re.sub(r'\s+', '', s)
        
        if not s or s in cls.FO_SYMBOLS:
            return "None"
        if FormulaChecker.is_formula(s):
            return "Formula"
        if TermChecker.is_term(s):
            return "Term"
        if TermChecker.is_constant(s):
            return "Constant"
        if TermChecker.is_variable(s):
            return "Variable"
        return "None"

if __name__ == "__main__":
    user_input = input()
    print(InputClassifier.classify(user_input))