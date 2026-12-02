grammar lab6;

program   : 'program' ID 'var' idList ':' 'real' NL+ 'begin' NL+ stmtList 'end.' NL* EOF ;

idList    : ID (',' ID)* ;
stmtList  : (stmt NL+)+ ;

stmt      : ('read' | 'write') '(' idList ')'                          # IoStmt
          | ID ':=' expr                                               # Assign
          | 'goto' ID                                                  # Goto
          | ID ':' stmt                                                # Labeled
          | 'for' ID '=' expr 'to' expr 'step' expr 'do' NL+ stmtList 'next'   # ForStmt
          | 'if' logExpr NL+ stmtList 'else' NL+ stmtList 'endif'      # IfStmt
          ;

expr      : expr op=('*' | '/') expr                                   # MulDiv
          | expr op=('+' | '-') expr                                   # AddSub
          | '(' expr ')'                                               # Parens
          | ID                                                         # Var
          | CONST                                                      # Num
          ;

logExpr   : 'not' logExpr                                              # Not
          | logExpr 'and' logExpr                                      # And
          | logExpr 'or' logExpr                                       # Or
          | '[' logExpr ']'                                            # Brackets
          | expr REL expr                                              # Rel
          ;

REL   : '==' | '!=' | '<=' | '>=' | '<' | '>' ;
ID    : [a-z] [a-z0-9]* ;
CONST : [0-9]+ ('.' [0-9]*)? | '.' [0-9]+ ;
NL    : '\r'? '\n' ;
WS    : [ \t]+ -> skip ;

