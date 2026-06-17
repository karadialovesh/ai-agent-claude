import ast
import operator

operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}

def safe_eval(node):
    if isinstance(node, ast.Constant):
        return node.value

    if isinstance(node, ast.BinOp):
        return operators[type(node.op)](
            safe_eval(node.left),
            safe_eval(node.right)
        )

    raise ValueError("Invalid expression")

def calculate(expression):
    tree = ast.parse(expression, mode="eval")
    return str(safe_eval(tree.body))