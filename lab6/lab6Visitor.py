# Generated from lab6.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .lab6Parser import lab6Parser
else:
    from lab6Parser import lab6Parser

# This class defines a complete generic visitor for a parse tree produced by lab6Parser.

class lab6Visitor(ParseTreeVisitor):

    # Visit a parse tree produced by lab6Parser#program.
    def visitProgram(self, ctx:lab6Parser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#idList.
    def visitIdList(self, ctx:lab6Parser.IdListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#stmtList.
    def visitStmtList(self, ctx:lab6Parser.StmtListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#IoStmt.
    def visitIoStmt(self, ctx:lab6Parser.IoStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Assign.
    def visitAssign(self, ctx:lab6Parser.AssignContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Goto.
    def visitGoto(self, ctx:lab6Parser.GotoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Labeled.
    def visitLabeled(self, ctx:lab6Parser.LabeledContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#ForStmt.
    def visitForStmt(self, ctx:lab6Parser.ForStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#IfStmt.
    def visitIfStmt(self, ctx:lab6Parser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#MulDiv.
    def visitMulDiv(self, ctx:lab6Parser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#AddSub.
    def visitAddSub(self, ctx:lab6Parser.AddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Parens.
    def visitParens(self, ctx:lab6Parser.ParensContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Var.
    def visitVar(self, ctx:lab6Parser.VarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Num.
    def visitNum(self, ctx:lab6Parser.NumContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Not.
    def visitNot(self, ctx:lab6Parser.NotContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Or.
    def visitOr(self, ctx:lab6Parser.OrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Brackets.
    def visitBrackets(self, ctx:lab6Parser.BracketsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#And.
    def visitAnd(self, ctx:lab6Parser.AndContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by lab6Parser#Rel.
    def visitRel(self, ctx:lab6Parser.RelContext):
        return self.visitChildren(ctx)



del lab6Parser