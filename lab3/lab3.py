# -*- coding: utf-8 -*-
"""Lab 3. Syntax analyzer: pushdown automaton (PDA) with sub-automata.
Variant 16: syntax analysis algorithm no. 2 - pushdown automaton."""

import lab2

END = 0  # code of the artificial lexeme «end of text»
NAMES = {
    code: text for text, code in {**lab2.KEYWORDS, **lab2.SINGLE, **lab2.DOUBLE}.items()
}
NAMES.update(
    {39: "identifier", 40: "constant", 23: "¶ (end of line)", END: "end of text"}
)

STMT = {15, 16, 39, 6, 11, 14}  # lexemes that start a <statement>
REL = {33, 34, 35, 36, 37, 38}  # relation signs

# Sub-automata: initial state -> nonterminal name
SUBS = {
    11: "<id list>",
    21: "<stmt list>",
    31: "<statement>",
    41: "<loop>",
    51: "<expr>",
    53: "<term>",
    55: "<factor>",
    61: "<if stmt>",
    71: "<logic expr>",
    73: "<logic term>",
    75: "<logic factor>",
    81: "<relation>",
}

# Transition table. Row: (state, input lexeme codes or None, whether to consume the lexeme,
#                         next state (return state when a sub-automaton is called), sub-automaton)
TABLE = [
    # main automaton <program>
    (1, {1}, True, 2, None),
    (2, {39}, True, 3, None),
    (3, {2}, True, 4, 11),
    (4, {21}, True, 5, None),
    (5, {5}, True, 6, None),
    (6, {23}, True, 7, None),
    (7, {3}, True, 8, None),
    (8, {23}, True, 9, 21),
    (9, {4}, True, 10, None),
    # <id list> ::= id { , id }
    (11, {39}, True, 12, None),
    (12, {20}, True, 11, None),
    # <stmt list> ::= <statement> ¶ { <statement> ¶ }
    (21, None, False, 22, 31),
    (22, {23}, True, 23, None),
    (23, STMT, False, 22, 31),
    # <statement>
    (31, {15, 16}, True, 32, None),
    (31, {39}, True, 34, None),
    (31, {14}, True, 35, None),
    (31, {6}, False, 36, 41),
    (31, {11}, False, 36, 61),
    (32, {28}, True, 33, 11),
    (33, {29}, True, 36, None),
    (34, {22}, True, 36, 51),
    (34, {21}, True, 36, 31),
    (35, {39}, True, 36, None),
    # <loop> ::= for id = <expr> to <expr> step <expr> do ¶ <stmt list> next
    (41, {6}, True, 42, None),
    (42, {39}, True, 43, None),
    (43, {32}, True, 44, 51),
    (44, {7}, True, 45, 51),
    (45, {8}, True, 46, 51),
    (46, {9}, True, 47, None),
    (47, {23}, True, 48, 21),
    (48, {10}, True, 49, None),
    # <expr> ::= <term> { (+|-) <term> },  <term> ::= <factor> { (*|/) <factor> }
    (51, None, False, 52, 53),
    (52, {24, 25}, True, 51, None),
    (53, None, False, 54, 55),
    (54, {26, 27}, True, 53, None),
    # <factor> ::= id | const | ( <expr> )
    (55, {39, 40}, True, 57, None),
    (55, {28}, True, 56, 51),
    (56, {29}, True, 57, None),
    # <if stmt> ::= if <logic expr> ¶ <stmt list> else ¶ <stmt list> endif
    (61, {11}, True, 62, 71),
    (62, {23}, True, 63, 21),
    (63, {12}, True, 64, None),
    (64, {23}, True, 65, 21),
    (65, {13}, True, 66, None),
    # <logic expr> ::= <logic term> { or <logic term> },  <logic term> ::= <logic factor> { and <logic factor> }
    (71, None, False, 72, 73),
    (72, {17}, True, 71, None),
    (73, None, False, 74, 75),
    (74, {18}, True, 73, None),
    # <logic factor> ::= not <logic factor> | [ <logic expr> ] | <relation>
    (75, {19}, True, 77, 75),
    (75, {30}, True, 76, 71),
    (76, {31}, True, 77, None),
    (75, {39, 40, 28}, False, 77, 81),
    # <relation> ::= <expr> <relation sign> <expr>
    (81, None, False, 82, 51),
    (82, REL, True, 83, 51),
]
# states where, on a mismatching lexeme, [≠] exit (return from the stack) is performed
EXIT = {12, 23, 36, 49, 52, 54, 57, 66, 72, 74, 77, 83}
FINAL = 10

ROWS = {}
for _row in TABLE:
    ROWS.setdefault(_row[0], []).append(_row)


def expect_name(code):
    return NAMES[code] if code in (39, 40, 23, END) else f"«{NAMES[code]}»"


def show(tok):
    code, text = tok[2], tok[1]
    return NAMES[code] if code in (END, 23) else f"«{text}»"


def parse(tokens):
    """PDA. Returns (success, steps, error). Step = (no., lexeme, state, action, stack after the action).
    Error = (line, message) or None."""
    last_line = tokens[-1][0] if tokens else 1
    toks = list(tokens) + [(last_line, "", END, "")]
    pos, state, stack, steps = 0, 1, [], []

    def log(action):
        steps.append((len(steps) + 1, show(cur), state, action, list(stack)))

    while True:
        cur = toks[pos]
        if state == FINAL:
            if cur[2] == END:
                log("end of text: parsing finished successfully")
                return True, steps, None
            log("ERROR")
            return (
                False,
                steps,
                (cur[0], f"no other lexemes allowed after «end.», found {show(cur)}"),
            )
        chosen = next(
            (r for r in ROWS.get(state, []) if r[1] is None or cur[2] in r[1]), None
        )
        if chosen is None:
            if state in EXIT:
                ret = stack.pop()
                log(
                    f"exit, return to state {ret}"
                    if state not in ROWS
                    else f"[≠] exit, return to state {ret}"
                )
                state = ret
                continue
            expected = sorted(
                {expect_name(c) for r in ROWS.get(state, []) if r[1] for c in r[1]}
            )
            log("ERROR")
            return (
                False,
                steps,
                (cur[0], f'expected {", ".join(expected)}, found {show(cur)}'),
            )
        _, codes, consume, nxt, call = chosen
        parts = []
        if consume:
            parts.append(f"accept {show(cur)}")
            pos += 1
        if call:
            stack.append(nxt)
            parts.append(f"sub-automaton {SUBS[call]}, ↓{nxt}")
            new_state = call
        else:
            new_state = nxt
        log(", ".join(parts) + f" → {new_state}")
        state = new_state


def analyze(text):
    """Lexical -> syntax -> semantic analysis. Returns (tokens, idn, con, steps, errors).
    Errors = [(line, message)]; analysis stops at the first stage that reports errors.
    """
    tokens, idn, con, errors = lab2.scan(text, semantic=False)
    if errors:
        return tokens, idn, con, [], errors
    ok, steps, err = parse(tokens)
    if not ok:
        return tokens, idn, con, steps, [err]
    sem = []
    lab2.check(tokens, sem)
    sem.sort(key=lambda e: e[0])
    return tokens, idn, con, steps, sem
