# Generated from lab6.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .lab6Parser import lab6Parser
else:
    from lab6Parser import lab6Parser

# This class defines a complete listener for a parse tree produced by lab6Parser.
class lab6Listener(ParseTreeListener):

    # Enter a parse tree produced by lab6Parser#program.
    def enterProgram(self, ctx:lab6Parser.ProgramContext):
        pass

    # Exit a parse tree produced by lab6Parser#program.
    def exitProgram(self, ctx:lab6Parser.ProgramContext):
        pass


    # Enter a parse tree produced by lab6Parser#idList.
    def enterIdList(self, ctx:lab6Parser.IdListContext):
        pass

    # Exit a parse tree produced by lab6Parser#idList.
    def exitIdList(self, ctx:lab6Parser.IdListContext):
        pass


    # Enter a parse tree produced by lab6Parser#stmtList.
    def enterStmtList(self, ctx:lab6Parser.StmtListContext):
        pass

    # Exit a parse tree produced by lab6Parser#stmtList.
    def exitStmtList(self, ctx:lab6Parser.StmtListContext):
        pass


    # Enter a parse tree produced by lab6Parser#IoStmt.
    def enterIoStmt(self, ctx:lab6Parser.IoStmtContext):
        pass

    # Exit a parse tree produced by lab6Parser#IoStmt.
    def exitIoStmt(self, ctx:lab6Parser.IoStmtContext):
        pass


    # Enter a parse tree produced by lab6Parser#Assign.
    def enterAssign(self, ctx:lab6Parser.AssignContext):
        pass

    # Exit a parse tree produced by lab6Parser#Assign.
    def exitAssign(self, ctx:lab6Parser.AssignContext):
        pass


    # Enter a parse tree produced by lab6Parser#Goto.
    def enterGoto(self, ctx:lab6Parser.GotoContext):
        pass

    # Exit a parse tree produced by lab6Parser#Goto.
    def exitGoto(self, ctx:lab6Parser.GotoContext):
        pass


    # Enter a parse tree produced by lab6Parser#Labeled.
    def enterLabeled(self, ctx:lab6Parser.LabeledContext):
        pass

    # Exit a parse tree produced by lab6Parser#Labeled.
    def exitLabeled(self, ctx:lab6Parser.LabeledContext):
        pass


    # Enter a parse tree produced by lab6Parser#ForStmt.
    def enterForStmt(self, ctx:lab6Parser.ForStmtContext):
        pass

    # Exit a parse tree produced by lab6Parser#ForStmt.
    def exitForStmt(self, ctx:lab6Parser.ForStmtContext):
        pass


    # Enter a parse tree produced by lab6Parser#IfStmt.
    def enterIfStmt(self, ctx:lab6Parser.IfStmtContext):
        pass

    # Exit a parse tree produced by lab6Parser#IfStmt.
    def exitIfStmt(self, ctx:lab6Parser.IfStmtContext):
        pass


    # Enter a parse tree produced by lab6Parser#MulDiv.
    def enterMulDiv(self, ctx:lab6Parser.MulDivContext):
        pass

    # Exit a parse tree produced by lab6Parser#MulDiv.
    def exitMulDiv(self, ctx:lab6Parser.MulDivContext):
        pass


    # Enter a parse tree produced by lab6Parser#AddSub.
    def enterAddSub(self, ctx:lab6Parser.AddSubContext):
        pass

    # Exit a parse tree produced by lab6Parser#AddSub.
    def exitAddSub(self, ctx:lab6Parser.AddSubContext):
        pass


    # Enter a parse tree produced by lab6Parser#Parens.
    def enterParens(self, ctx:lab6Parser.ParensContext):
        pass

    # Exit a parse tree produced by lab6Parser#Parens.
    def exitParens(self, ctx:lab6Parser.ParensContext):
        pass


    # Enter a parse tree produced by lab6Parser#Var.
    def enterVar(self, ctx:lab6Parser.VarContext):
        pass

    # Exit a parse tree produced by lab6Parser#Var.
    def exitVar(self, ctx:lab6Parser.VarContext):
        pass


    # Enter a parse tree produced by lab6Parser#Num.
    def enterNum(self, ctx:lab6Parser.NumContext):
        pass

    # Exit a parse tree produced by lab6Parser#Num.
    def exitNum(self, ctx:lab6Parser.NumContext):
        pass


    # Enter a parse tree produced by lab6Parser#Not.
    def enterNot(self, ctx:lab6Parser.NotContext):
        pass

    # Exit a parse tree produced by lab6Parser#Not.
    def exitNot(self, ctx:lab6Parser.NotContext):
        pass


    # Enter a parse tree produced by lab6Parser#Or.
    def enterOr(self, ctx:lab6Parser.OrContext):
        pass

    # Exit a parse tree produced by lab6Parser#Or.
    def exitOr(self, ctx:lab6Parser.OrContext):
        pass


    # Enter a parse tree produced by lab6Parser#Brackets.
    def enterBrackets(self, ctx:lab6Parser.BracketsContext):
        pass

    # Exit a parse tree produced by lab6Parser#Brackets.
    def exitBrackets(self, ctx:lab6Parser.BracketsContext):
        pass


    # Enter a parse tree produced by lab6Parser#And.
    def enterAnd(self, ctx:lab6Parser.AndContext):
        pass

    # Exit a parse tree produced by lab6Parser#And.
    def exitAnd(self, ctx:lab6Parser.AndContext):
        pass


    # Enter a parse tree produced by lab6Parser#Rel.
    def enterRel(self, ctx:lab6Parser.RelContext):
        pass

    # Exit a parse tree produced by lab6Parser#Rel.
    def exitRel(self, ctx:lab6Parser.RelContext):
        pass



del lab6Parser