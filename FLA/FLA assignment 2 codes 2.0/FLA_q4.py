import json
import re
from typing import Dict, List, Optional, Set, Tuple, Union

class FOLParser:
    """Handles parsing of first-order logic expressions into expression trees."""
    
    class Alphabet:
        EQUALITY = "="
        NEGATION = "!"
        CONJUNCTION = "&"
        DISJUNCTION = "|"
        IMPLICATION = ">"
        FORALL = "@"
        EXISTS = "#"
        DESCEND = "("
        ASCEND = ")"
        SEPARATOR = ","
    
    class ExpressionNode:
        """Represents a node in the expression tree."""
        
        def __init__(self, value: str, children: List['FOLParser.ExpressionNode'] = None):
            self.value = value.strip()
            self.children = children if children is not None else []
        
        def __str__(self, level=0) -> str:
            ret = "\t" * level + self.value + "\n"
            for child in self.children:
                ret += child.__str__(level + 1)
            return ret
        
        def to_prefix(self) -> str:
            """Convert the tree back to prefix notation."""
            if not self.children:
                return self.value
            return (f"{self.value}{self.Alphabet.DESCEND}" + 
                    f"{self.Alphabet.SEPARATOR.join(child.to_prefix() for child in self.children)}" +
                    f"{self.Alphabet.ASCEND}")

    @staticmethod
    def parse(expression: str) -> Optional['FOLParser.ExpressionNode']:
        """Parse a prefix notation string into an expression tree."""
        expression = re.sub(r'\s+', '', expression)
        stack = []
        current = []
        i = 0
        
        while i < len(expression):
            c = expression[i]
            
            if c == FOLParser.Alphabet.DESCEND:
                stack.append(current)
                current = []
                i += 1
            elif c == FOLParser.Alphabet.ASCEND:
                if not stack:
                    return None
                parent = stack.pop()
                if current:
                    parent.append(FOLParser.ExpressionNode(current[0], current[1:]))
                current = parent
                i += 1
            elif c == FOLParser.Alphabet.SEPARATOR:
                if current:
                    stack[-1].append(FOLParser.ExpressionNode(current[0], current[1:]))
                    current = []
                i += 1
            else:
                token = []
                while (i < len(expression) and 
                       expression[i] not in {FOLParser.Alphabet.DESCEND, 
                                           FOLParser.Alphabet.ASCEND, 
                                           FOLParser.Alphabet.SEPARATOR}):
                    token.append(expression[i])
                    i += 1
                current.append(''.join(token))
        
        if stack or not current:
            return None
        
        if len(current) == 1 and isinstance(current[0], FOLParser.ExpressionNode):
            return current[0]
        
        if len(current) > 1:
            return FOLParser.ExpressionNode(current[0], current[1:])
        
        return None

class ModelEvaluator:
    """Evaluates FOL expressions against a given model."""
    
    def __init__(self, model_data: Dict):
        self.domain = model_data.get("domain", [])
        self.interpretations = model_data.get("interpretations", {})
        self._process_interpretations()
    
    def _process_interpretations(self) -> None:
        """Preprocess interpretations for efficient evaluation."""
        self.predicates = {}
        self.functions = {}
        self.constants = {}
        
        for symbol, interpretation in self.interpretations.items():
            if isinstance(interpretation, dict):
                self.functions[symbol] = interpretation
            elif isinstance(interpretation, list):
                self.predicates[symbol] = set()
                for item in interpretation:
                    if isinstance(item, str):
                        self.predicates[symbol].add(tuple(item.split(',')))
                    else:
                        self.predicates[symbol].add((str(item),))
            else:
                self.constants[symbol] = str(interpretation)
    
    def evaluate(self, node: FOLParser.ExpressionNode, 
                assignment: Dict[str, str] = None) -> bool:
        """Evaluate an expression tree against the model."""
        if assignment is None:
            assignment = {}
        
        if not node:
            return False
        
        # Handle logical operators
        if node.value == FOLParser.Alphabet.EQUALITY:
            left = self._evaluate_term(node.children[0], assignment)
            right = self._evaluate_term(node.children[1], assignment)
            return left == right
        
        elif node.value == FOLParser.Alphabet.NEGATION:
            return not self.evaluate(node.children[0], assignment)
        
        elif node.value == FOLParser.Alphabet.CONJUNCTION:
            return (self.evaluate(node.children[0], assignment) and 
                    self.evaluate(node.children[1], assignment))
        
        elif node.value == FOLParser.Alphabet.DISJUNCTION:
            return (self.evaluate(node.children[0], assignment) or 
                    self.evaluate(node.children[1], assignment))
        
        elif node.value == FOLParser.Alphabet.IMPLICATION:
            return (not self.evaluate(node.children[0], assignment) or 
                    self.evaluate(node.children[1], assignment))
        
        # Handle quantifiers
        elif node.value.startswith(FOLParser.Alphabet.FORALL):
            var = node.value[1:]
            return all(
                self.evaluate(node.children[0], {**assignment, var: element})
                for element in self.domain
            )
        
        elif node.value.startswith(FOLParser.Alphabet.EXISTS):
            var = node.value[1:]
            return any(
                self.evaluate(node.children[0], {**assignment, var: element})
                for element in self.domain
            )
        
        # Handle predicates
        elif node.value in self.predicates:
            args = tuple(
                self._evaluate_term(child, assignment)
                for child in node.children
            )
            return all(arg in self.domain for arg in args) and args in self.predicates[node.value]
        
        # Handle terms
        else:
            term_value = self._evaluate_term(node, assignment)
            return term_value in self.domain
    
    def _evaluate_term(self, node: FOLParser.ExpressionNode, 
                      assignment: Dict[str, str]) -> str:
        """Evaluate a term and return its value."""
        if not node:
            return ""
        
        # Variable lookup
        if node.value in assignment:
            return assignment[node.value]
        
        # Constant lookup
        if node.value in self.constants:
            return self.constants[node.value]
        
        # Function application
        if node.value in self.functions and node.children:
            args = [self._evaluate_term(child, assignment) for child in node.children]
            if any(arg not in self.domain for arg in args):
                return ""
            return self.functions[node.value].get(",".join(args), "")
        
        # Direct value (must be in domain)
        return node.value if node.value in self.domain else ""

def main():
    """Main execution loop."""
    try:
        model_data = json.loads(input().strip())
    except json.JSONDecodeError:
        print("Invalid model format")
        return
    
    evaluator = ModelEvaluator(model_data)
    parser = FOLParser()
    
    while True:
        formula = input().strip()
        if formula.lower() == "done":
            break
        
        tree = parser.parse(formula)
        result = evaluator.evaluate(tree)
        print("T" if result else "F")

if __name__ == "__main__":
    main()