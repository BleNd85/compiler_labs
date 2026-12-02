import sys
from antlr4 import FileStream, CommonTokenStream, ParseTreeWalker
from antlr4.error.ErrorListener import ErrorListener
from lab6Lexer import lab6Lexer
from lab6Parser import lab6Parser
from lab6Listener import lab6Listener
from lab6Visitor import lab6Visitor


class Errors(ErrorListener):
    def __init__(self):
        self.items = []

    def syntaxError(self, recognizer, symbol, line, column, msg, e):
        self.items.append(f"line {line}:{column} {msg}")


class Declared(lab6Listener):

    def __init__(self):
        self.declared, self.labels, self.errors = set(), set(), []
        self.used = []
        self.assigns = []

    def enterProgram(self, ctx):
        self.declared = {t.getText() for t in ctx.idList().ID()}

    def enterLabeled(self, ctx):
        self.labels.add(ctx.ID().getText())

    def enterGoto(self, ctx):
        self.used.append(("goto", ctx.ID().getText(), ctx.start.line))

    def enterVar(self, ctx):
        self.used.append(("var", ctx.ID().getText(), ctx.start.line))

    def enterIoStmt(self, ctx):
        for t in ctx.idList().ID():
            self.used.append(("var", t.getText(), t.symbol.line))

    def enterForStmt(self, ctx):
        self.used.append(("var", ctx.ID().getText(), ctx.start.line))

    def enterAssign(self, ctx):
        self.assigns.append(ctx)
        self.used.append(("var", ctx.ID().getText(), ctx.start.line))

    def exitProgram(self, ctx):
        for kind, name, line in self.used:
            if kind == "var" and name not in self.declared:
                self.errors.append(f"line {line}: undeclared identifier «{name}»")
            if kind == "goto" and name not in self.labels:
                self.errors.append(f"line {line}: goto to an undefined label «{name}»")


class Calc(lab6Visitor):

    def __init__(self, mem):
        self.mem = mem

    def visitNum(self, ctx):
        return float(ctx.CONST().getText())

    def visitVar(self, ctx):
        return self.mem[ctx.ID().getText()]

    def visitParens(self, ctx):
        return self.visit(ctx.expr())

    def visitMulDiv(self, ctx):
        a, b = self.visit(ctx.expr(0)), self.visit(ctx.expr(1))
        return a * b if ctx.op.text == "*" else a / b

    def visitAddSub(self, ctx):
        a, b = self.visit(ctx.expr(0)), self.visit(ctx.expr(1))
        return a + b if ctx.op.text == "+" else a - b


def main():
    errs = Errors()
    lexer = lab6Lexer(FileStream(sys.argv[1], encoding="utf-8"))
    lexer.removeErrorListeners()
    lexer.addErrorListener(errs)
    parser = lab6Parser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(errs)
    tree = parser.program()
    if errs.items:
        print("\n".join(errs.items))
        return
    print(tree.toStringTree(recog=parser))
    chk = Declared()
    ParseTreeWalker().walk(chk, tree)
    print("\n".join(chk.errors) or "No semantic errors")
    # Visitor example: value of the right-hand side of every assignment
# for the given values of the variables
    mem = {'i': 1.0, 's': 10.0, 'sum': 0.0, 'p': 1.0}
    print("Values for the Visitor:", mem)
    for st in chk.assigns:
        try:
            value = Calc(mem).visit(st.expr())
            print(
                f"line {st.start.line}: {st.ID().getText()} := {st.expr().getText()}  ->  {value}"
            )
        except (KeyError, ZeroDivisionError):
            pass


if __name__ == "__main__":
    main()
