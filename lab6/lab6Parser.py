# Generated from lab6.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,36,151,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,1,0,1,
        0,1,0,1,0,1,0,1,0,1,0,4,0,20,8,0,11,0,12,0,21,1,0,1,0,4,0,26,8,0,
        11,0,12,0,27,1,0,1,0,1,0,5,0,33,8,0,10,0,12,0,36,9,0,1,0,1,0,1,1,
        1,1,1,1,5,1,43,8,1,10,1,12,1,46,9,1,1,2,1,2,4,2,50,8,2,11,2,12,2,
        51,4,2,54,8,2,11,2,12,2,55,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,
        3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,4,3,81,8,3,
        11,3,12,3,82,1,3,1,3,1,3,1,3,1,3,1,3,4,3,91,8,3,11,3,12,3,92,1,3,
        1,3,1,3,4,3,98,8,3,11,3,12,3,99,1,3,1,3,1,3,3,3,105,8,3,1,4,1,4,
        1,4,1,4,1,4,1,4,1,4,3,4,114,8,4,1,4,1,4,1,4,1,4,1,4,1,4,5,4,122,
        8,4,10,4,12,4,125,9,4,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,3,5,138,8,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,146,8,5,10,5,12,5,149,
        9,5,1,5,0,2,8,10,6,0,2,4,6,8,10,0,3,1,0,8,9,1,0,23,24,1,0,25,26,
        166,0,12,1,0,0,0,2,39,1,0,0,0,4,53,1,0,0,0,6,104,1,0,0,0,8,113,1,
        0,0,0,10,137,1,0,0,0,12,13,5,1,0,0,13,14,5,33,0,0,14,15,5,2,0,0,
        15,16,3,2,1,0,16,17,5,3,0,0,17,19,5,4,0,0,18,20,5,35,0,0,19,18,1,
        0,0,0,20,21,1,0,0,0,21,19,1,0,0,0,21,22,1,0,0,0,22,23,1,0,0,0,23,
        25,5,5,0,0,24,26,5,35,0,0,25,24,1,0,0,0,26,27,1,0,0,0,27,25,1,0,
        0,0,27,28,1,0,0,0,28,29,1,0,0,0,29,30,3,4,2,0,30,34,5,6,0,0,31,33,
        5,35,0,0,32,31,1,0,0,0,33,36,1,0,0,0,34,32,1,0,0,0,34,35,1,0,0,0,
        35,37,1,0,0,0,36,34,1,0,0,0,37,38,5,0,0,1,38,1,1,0,0,0,39,44,5,33,
        0,0,40,41,5,7,0,0,41,43,5,33,0,0,42,40,1,0,0,0,43,46,1,0,0,0,44,
        42,1,0,0,0,44,45,1,0,0,0,45,3,1,0,0,0,46,44,1,0,0,0,47,49,3,6,3,
        0,48,50,5,35,0,0,49,48,1,0,0,0,50,51,1,0,0,0,51,49,1,0,0,0,51,52,
        1,0,0,0,52,54,1,0,0,0,53,47,1,0,0,0,54,55,1,0,0,0,55,53,1,0,0,0,
        55,56,1,0,0,0,56,5,1,0,0,0,57,58,7,0,0,0,58,59,5,10,0,0,59,60,3,
        2,1,0,60,61,5,11,0,0,61,105,1,0,0,0,62,63,5,33,0,0,63,64,5,12,0,
        0,64,105,3,8,4,0,65,66,5,13,0,0,66,105,5,33,0,0,67,68,5,33,0,0,68,
        69,5,3,0,0,69,105,3,6,3,0,70,71,5,14,0,0,71,72,5,33,0,0,72,73,5,
        15,0,0,73,74,3,8,4,0,74,75,5,16,0,0,75,76,3,8,4,0,76,77,5,17,0,0,
        77,78,3,8,4,0,78,80,5,18,0,0,79,81,5,35,0,0,80,79,1,0,0,0,81,82,
        1,0,0,0,82,80,1,0,0,0,82,83,1,0,0,0,83,84,1,0,0,0,84,85,3,4,2,0,
        85,86,5,19,0,0,86,105,1,0,0,0,87,88,5,20,0,0,88,90,3,10,5,0,89,91,
        5,35,0,0,90,89,1,0,0,0,91,92,1,0,0,0,92,90,1,0,0,0,92,93,1,0,0,0,
        93,94,1,0,0,0,94,95,3,4,2,0,95,97,5,21,0,0,96,98,5,35,0,0,97,96,
        1,0,0,0,98,99,1,0,0,0,99,97,1,0,0,0,99,100,1,0,0,0,100,101,1,0,0,
        0,101,102,3,4,2,0,102,103,5,22,0,0,103,105,1,0,0,0,104,57,1,0,0,
        0,104,62,1,0,0,0,104,65,1,0,0,0,104,67,1,0,0,0,104,70,1,0,0,0,104,
        87,1,0,0,0,105,7,1,0,0,0,106,107,6,4,-1,0,107,108,5,10,0,0,108,109,
        3,8,4,0,109,110,5,11,0,0,110,114,1,0,0,0,111,114,5,33,0,0,112,114,
        5,34,0,0,113,106,1,0,0,0,113,111,1,0,0,0,113,112,1,0,0,0,114,123,
        1,0,0,0,115,116,10,5,0,0,116,117,7,1,0,0,117,122,3,8,4,6,118,119,
        10,4,0,0,119,120,7,2,0,0,120,122,3,8,4,5,121,115,1,0,0,0,121,118,
        1,0,0,0,122,125,1,0,0,0,123,121,1,0,0,0,123,124,1,0,0,0,124,9,1,
        0,0,0,125,123,1,0,0,0,126,127,6,5,-1,0,127,128,5,27,0,0,128,138,
        3,10,5,5,129,130,5,30,0,0,130,131,3,10,5,0,131,132,5,31,0,0,132,
        138,1,0,0,0,133,134,3,8,4,0,134,135,5,32,0,0,135,136,3,8,4,0,136,
        138,1,0,0,0,137,126,1,0,0,0,137,129,1,0,0,0,137,133,1,0,0,0,138,
        147,1,0,0,0,139,140,10,4,0,0,140,141,5,28,0,0,141,146,3,10,5,5,142,
        143,10,3,0,0,143,144,5,29,0,0,144,146,3,10,5,4,145,139,1,0,0,0,145,
        142,1,0,0,0,146,149,1,0,0,0,147,145,1,0,0,0,147,148,1,0,0,0,148,
        11,1,0,0,0,149,147,1,0,0,0,16,21,27,34,44,51,55,82,92,99,104,113,
        121,123,137,145,147
    ]

class lab6Parser ( Parser ):

    grammarFileName = "lab6.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'program'", "'var'", "':'", "'real'", 
                     "'begin'", "'end.'", "','", "'read'", "'write'", "'('", 
                     "')'", "':='", "'goto'", "'for'", "'='", "'to'", "'step'", 
                     "'do'", "'next'", "'if'", "'else'", "'endif'", "'*'", 
                     "'/'", "'+'", "'-'", "'not'", "'and'", "'or'", "'['", 
                     "']'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "REL", "ID", "CONST", "NL", "WS" ]

    RULE_program = 0
    RULE_idList = 1
    RULE_stmtList = 2
    RULE_stmt = 3
    RULE_expr = 4
    RULE_logExpr = 5

    ruleNames =  [ "program", "idList", "stmtList", "stmt", "expr", "logExpr" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    T__27=28
    T__28=29
    T__29=30
    T__30=31
    REL=32
    ID=33
    CONST=34
    NL=35
    WS=36

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(lab6Parser.ID, 0)

        def idList(self):
            return self.getTypedRuleContext(lab6Parser.IdListContext,0)


        def stmtList(self):
            return self.getTypedRuleContext(lab6Parser.StmtListContext,0)


        def EOF(self):
            return self.getToken(lab6Parser.EOF, 0)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(lab6Parser.NL)
            else:
                return self.getToken(lab6Parser.NL, i)

        def getRuleIndex(self):
            return lab6Parser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = lab6Parser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 12
            self.match(lab6Parser.T__0)
            self.state = 13
            self.match(lab6Parser.ID)
            self.state = 14
            self.match(lab6Parser.T__1)
            self.state = 15
            self.idList()
            self.state = 16
            self.match(lab6Parser.T__2)
            self.state = 17
            self.match(lab6Parser.T__3)
            self.state = 19 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 18
                self.match(lab6Parser.NL)
                self.state = 21 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==35):
                    break

            self.state = 23
            self.match(lab6Parser.T__4)
            self.state = 25 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 24
                self.match(lab6Parser.NL)
                self.state = 27 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==35):
                    break

            self.state = 29
            self.stmtList()
            self.state = 30
            self.match(lab6Parser.T__5)
            self.state = 34
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==35:
                self.state = 31
                self.match(lab6Parser.NL)
                self.state = 36
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 37
            self.match(lab6Parser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(lab6Parser.ID)
            else:
                return self.getToken(lab6Parser.ID, i)

        def getRuleIndex(self):
            return lab6Parser.RULE_idList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdList" ):
                listener.enterIdList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdList" ):
                listener.exitIdList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdList" ):
                return visitor.visitIdList(self)
            else:
                return visitor.visitChildren(self)




    def idList(self):

        localctx = lab6Parser.IdListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_idList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 39
            self.match(lab6Parser.ID)
            self.state = 44
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==7:
                self.state = 40
                self.match(lab6Parser.T__6)
                self.state = 41
                self.match(lab6Parser.ID)
                self.state = 46
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lab6Parser.StmtContext)
            else:
                return self.getTypedRuleContext(lab6Parser.StmtContext,i)


        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(lab6Parser.NL)
            else:
                return self.getToken(lab6Parser.NL, i)

        def getRuleIndex(self):
            return lab6Parser.RULE_stmtList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStmtList" ):
                listener.enterStmtList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStmtList" ):
                listener.exitStmtList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStmtList" ):
                return visitor.visitStmtList(self)
            else:
                return visitor.visitChildren(self)




    def stmtList(self):

        localctx = lab6Parser.StmtListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_stmtList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 53 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 47
                self.stmt()
                self.state = 49 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 48
                    self.match(lab6Parser.NL)
                    self.state = 51 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not (_la==35):
                        break

                self.state = 55 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 8591008512) != 0)):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return lab6Parser.RULE_stmt

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class GotoContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(lab6Parser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGoto" ):
                listener.enterGoto(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGoto" ):
                listener.exitGoto(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGoto" ):
                return visitor.visitGoto(self)
            else:
                return visitor.visitChildren(self)


    class IfStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def logExpr(self):
            return self.getTypedRuleContext(lab6Parser.LogExprContext,0)

        def stmtList(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lab6Parser.StmtListContext)
            else:
                return self.getTypedRuleContext(lab6Parser.StmtListContext,i)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(lab6Parser.NL)
            else:
                return self.getToken(lab6Parser.NL, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfStmt" ):
                listener.enterIfStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfStmt" ):
                listener.exitIfStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStmt" ):
                return visitor.visitIfStmt(self)
            else:
                return visitor.visitChildren(self)


    class LabeledContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(lab6Parser.ID, 0)
        def stmt(self):
            return self.getTypedRuleContext(lab6Parser.StmtContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLabeled" ):
                listener.enterLabeled(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLabeled" ):
                listener.exitLabeled(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLabeled" ):
                return visitor.visitLabeled(self)
            else:
                return visitor.visitChildren(self)


    class AssignContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(lab6Parser.ID, 0)
        def expr(self):
            return self.getTypedRuleContext(lab6Parser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAssign" ):
                listener.enterAssign(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAssign" ):
                listener.exitAssign(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssign" ):
                return visitor.visitAssign(self)
            else:
                return visitor.visitChildren(self)


    class IoStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def idList(self):
            return self.getTypedRuleContext(lab6Parser.IdListContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIoStmt" ):
                listener.enterIoStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIoStmt" ):
                listener.exitIoStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIoStmt" ):
                return visitor.visitIoStmt(self)
            else:
                return visitor.visitChildren(self)


    class ForStmtContext(StmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.StmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(lab6Parser.ID, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lab6Parser.ExprContext)
            else:
                return self.getTypedRuleContext(lab6Parser.ExprContext,i)

        def stmtList(self):
            return self.getTypedRuleContext(lab6Parser.StmtListContext,0)

        def NL(self, i:int=None):
            if i is None:
                return self.getTokens(lab6Parser.NL)
            else:
                return self.getToken(lab6Parser.NL, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterForStmt" ):
                listener.enterForStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitForStmt" ):
                listener.exitForStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStmt" ):
                return visitor.visitForStmt(self)
            else:
                return visitor.visitChildren(self)



    def stmt(self):

        localctx = lab6Parser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_stmt)
        self._la = 0 # Token type
        try:
            self.state = 104
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
            if la_ == 1:
                localctx = lab6Parser.IoStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 57
                _la = self._input.LA(1)
                if not(_la==8 or _la==9):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 58
                self.match(lab6Parser.T__9)
                self.state = 59
                self.idList()
                self.state = 60
                self.match(lab6Parser.T__10)
                pass

            elif la_ == 2:
                localctx = lab6Parser.AssignContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 62
                self.match(lab6Parser.ID)
                self.state = 63
                self.match(lab6Parser.T__11)
                self.state = 64
                self.expr(0)
                pass

            elif la_ == 3:
                localctx = lab6Parser.GotoContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 65
                self.match(lab6Parser.T__12)
                self.state = 66
                self.match(lab6Parser.ID)
                pass

            elif la_ == 4:
                localctx = lab6Parser.LabeledContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 67
                self.match(lab6Parser.ID)
                self.state = 68
                self.match(lab6Parser.T__2)
                self.state = 69
                self.stmt()
                pass

            elif la_ == 5:
                localctx = lab6Parser.ForStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 70
                self.match(lab6Parser.T__13)
                self.state = 71
                self.match(lab6Parser.ID)
                self.state = 72
                self.match(lab6Parser.T__14)
                self.state = 73
                self.expr(0)
                self.state = 74
                self.match(lab6Parser.T__15)
                self.state = 75
                self.expr(0)
                self.state = 76
                self.match(lab6Parser.T__16)
                self.state = 77
                self.expr(0)
                self.state = 78
                self.match(lab6Parser.T__17)
                self.state = 80 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 79
                    self.match(lab6Parser.NL)
                    self.state = 82 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not (_la==35):
                        break

                self.state = 84
                self.stmtList()
                self.state = 85
                self.match(lab6Parser.T__18)
                pass

            elif la_ == 6:
                localctx = lab6Parser.IfStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 87
                self.match(lab6Parser.T__19)
                self.state = 88
                self.logExpr(0)
                self.state = 90 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 89
                    self.match(lab6Parser.NL)
                    self.state = 92 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not (_la==35):
                        break

                self.state = 94
                self.stmtList()
                self.state = 95
                self.match(lab6Parser.T__20)
                self.state = 97 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 96
                    self.match(lab6Parser.NL)
                    self.state = 99 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not (_la==35):
                        break

                self.state = 101
                self.stmtList()
                self.state = 102
                self.match(lab6Parser.T__21)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return lab6Parser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class MulDivContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lab6Parser.ExprContext)
            else:
                return self.getTypedRuleContext(lab6Parser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMulDiv" ):
                listener.enterMulDiv(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMulDiv" ):
                listener.exitMulDiv(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDiv" ):
                return visitor.visitMulDiv(self)
            else:
                return visitor.visitChildren(self)


    class AddSubContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lab6Parser.ExprContext)
            else:
                return self.getTypedRuleContext(lab6Parser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAddSub" ):
                listener.enterAddSub(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAddSub" ):
                listener.exitAddSub(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddSub" ):
                return visitor.visitAddSub(self)
            else:
                return visitor.visitChildren(self)


    class ParensContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(lab6Parser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParens" ):
                listener.enterParens(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParens" ):
                listener.exitParens(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParens" ):
                return visitor.visitParens(self)
            else:
                return visitor.visitChildren(self)


    class VarContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(lab6Parser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVar" ):
                listener.enterVar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVar" ):
                listener.exitVar(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVar" ):
                return visitor.visitVar(self)
            else:
                return visitor.visitChildren(self)


    class NumContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CONST(self):
            return self.getToken(lab6Parser.CONST, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNum" ):
                listener.enterNum(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNum" ):
                listener.exitNum(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNum" ):
                return visitor.visitNum(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = lab6Parser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 8
        self.enterRecursionRule(localctx, 8, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 113
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [10]:
                localctx = lab6Parser.ParensContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 107
                self.match(lab6Parser.T__9)
                self.state = 108
                self.expr(0)
                self.state = 109
                self.match(lab6Parser.T__10)
                pass
            elif token in [33]:
                localctx = lab6Parser.VarContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 111
                self.match(lab6Parser.ID)
                pass
            elif token in [34]:
                localctx = lab6Parser.NumContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 112
                self.match(lab6Parser.CONST)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 123
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,12,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 121
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
                    if la_ == 1:
                        localctx = lab6Parser.MulDivContext(self, lab6Parser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 115
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 116
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==23 or _la==24):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 117
                        self.expr(6)
                        pass

                    elif la_ == 2:
                        localctx = lab6Parser.AddSubContext(self, lab6Parser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 118
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 119
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==25 or _la==26):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 120
                        self.expr(5)
                        pass

             
                self.state = 125
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,12,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class LogExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return lab6Parser.RULE_logExpr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class NotContext(LogExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.LogExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def logExpr(self):
            return self.getTypedRuleContext(lab6Parser.LogExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNot" ):
                listener.enterNot(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNot" ):
                listener.exitNot(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNot" ):
                return visitor.visitNot(self)
            else:
                return visitor.visitChildren(self)


    class OrContext(LogExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.LogExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def logExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lab6Parser.LogExprContext)
            else:
                return self.getTypedRuleContext(lab6Parser.LogExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOr" ):
                listener.enterOr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOr" ):
                listener.exitOr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOr" ):
                return visitor.visitOr(self)
            else:
                return visitor.visitChildren(self)


    class BracketsContext(LogExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.LogExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def logExpr(self):
            return self.getTypedRuleContext(lab6Parser.LogExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBrackets" ):
                listener.enterBrackets(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBrackets" ):
                listener.exitBrackets(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBrackets" ):
                return visitor.visitBrackets(self)
            else:
                return visitor.visitChildren(self)


    class AndContext(LogExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.LogExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def logExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lab6Parser.LogExprContext)
            else:
                return self.getTypedRuleContext(lab6Parser.LogExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAnd" ):
                listener.enterAnd(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAnd" ):
                listener.exitAnd(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAnd" ):
                return visitor.visitAnd(self)
            else:
                return visitor.visitChildren(self)


    class RelContext(LogExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a lab6Parser.LogExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lab6Parser.ExprContext)
            else:
                return self.getTypedRuleContext(lab6Parser.ExprContext,i)

        def REL(self):
            return self.getToken(lab6Parser.REL, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRel" ):
                listener.enterRel(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRel" ):
                listener.exitRel(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRel" ):
                return visitor.visitRel(self)
            else:
                return visitor.visitChildren(self)



    def logExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = lab6Parser.LogExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 10
        self.enterRecursionRule(localctx, 10, self.RULE_logExpr, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 137
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [27]:
                localctx = lab6Parser.NotContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 127
                self.match(lab6Parser.T__26)
                self.state = 128
                self.logExpr(5)
                pass
            elif token in [30]:
                localctx = lab6Parser.BracketsContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 129
                self.match(lab6Parser.T__29)
                self.state = 130
                self.logExpr(0)
                self.state = 131
                self.match(lab6Parser.T__30)
                pass
            elif token in [10, 33, 34]:
                localctx = lab6Parser.RelContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 133
                self.expr(0)
                self.state = 134
                self.match(lab6Parser.REL)
                self.state = 135
                self.expr(0)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 147
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,15,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 145
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,14,self._ctx)
                    if la_ == 1:
                        localctx = lab6Parser.AndContext(self, lab6Parser.LogExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_logExpr)
                        self.state = 139
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 140
                        self.match(lab6Parser.T__27)
                        self.state = 141
                        self.logExpr(5)
                        pass

                    elif la_ == 2:
                        localctx = lab6Parser.OrContext(self, lab6Parser.LogExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_logExpr)
                        self.state = 142
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 143
                        self.match(lab6Parser.T__28)
                        self.state = 144
                        self.logExpr(4)
                        pass

             
                self.state = 149
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,15,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[4] = self.expr_sempred
        self._predicates[5] = self.logExpr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 4)
         

    def logExpr_sempred(self, localctx:LogExprContext, predIndex:int):
            if predIndex == 2:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 3)
         




