import lab2
import lab3

# Priority table: the higher the priority, the later the operation leaves the stack
PRIO = {'(': 0, '[': 0, 'if': 0, 'for': 0,
        ')': 1, ']': 1, '¶': 1, 'to': 1, 'step': 1, 'do': 1, 'else': 1, 'next': 1, 'endif': 1,
        ':=': 2, 'or': 3, 'and': 4, 'not': 5,
        '==': 6, '!=': 6, '<': 6, '>': 6, '<=': 6, '>=': 6, '+': 7, '-': 7, '*': 8, '/': 8}
BINARY = {24, 25, 26, 27, 33, 34, 35, 36, 37, 38, 17, 18}     # ordinary binary operations


def el(e):
    """String form of a RPN element."""
    return e[1] + ':' if e[0] == 'def' else e[1]


def line(elements):
    return ' '.join(el(e) for e in elements)


def stack_text(stack):
    parts = []
    for s in stack:
        if s['t'] == 'if':
            parts.append(' '.join(['if'] + s['m']))
        elif s['t'] == 'for':
            parts.append(' '.join(['for'] + s['m']))
        else:
            parts.append(s['sym'])
    return '[' + ' | '.join(parts) + ']'


def build(tokens):
    """Returns (rpn, labels, steps).
    labels: label name -> index of its definition in rpn;
    steps: (no., input lexeme, operator stack, generated at this step, RPN so far)."""
    toks = list(tokens)
    taken = {t[1] for t in toks if t[2] == 39}
    counters = {'m': 0, 'r': 0}

    def fresh(prefix):
        while True:
            counters[prefix] += 1
            name = f'{prefix}{counters[prefix]}'
            if name not in taken:
                taken.add(name)
                return name

    out, stack, labels, steps = [], [], {}, []
    io = None

    def emit(kind, text):
        out.append((kind, text))

    def define(name):
        labels[name] = len(out)
        emit('def', name)

    def push_op(sym):
        stack.append({'t': 'op', 'sym': sym})

    def pop_ops(min_prio=0):
        """Pop operators with priority >= min_prio from the top of the stack."""
        while stack and stack[-1]['t'] == 'op' and PRIO[stack[-1]['sym']] >= min_prio:
            emit('op', stack.pop()['sym'])

    def pop_to_record():
        pop_ops(0)

    def pop_to_bracket(opener):
        pop_ops(0)
        assert stack and stack[-1]['t'] == 'br' and stack[-1]['sym'] == opener
        stack.pop()

    # skip the header: program ... begin ¶
    i = next(k for k, t in enumerate(toks) if t[2] == 3) + 2
    while i < len(toks):
        tok = toks[i]
        code, text = tok[2], tok[1]
        before = len(out)
        shown = text if code != 23 else '¶'
        if code == 4:                                          # end.
            pop_to_record()
        elif code in (15, 16):                                 # read / write
            io = 'read' if code == 15 else 'write'
        elif code == 28 and io:                                # ( in read/write
            pass
        elif code == 20:                                       # , in a list
            pass
        elif code == 29 and io:                                # ) in read/write
            io = None
        elif code == 39:
            if io:
                emit('id', text)
                emit('io', io)
            elif toks[i + 1][2] == 21:                         # label:
                define(text)
                shown = text + ' :'
                i += 1
            else:
                emit('id', text)
        elif code == 40:
            emit('const', text)
        elif code == 14:                                       # goto <label>
            emit('lab', toks[i + 1][1])
            emit('jump', 'БП')
            shown = 'goto ' + toks[i + 1][1]
            i += 1
        elif code in (28, 30):                                 # ( [
            stack.append({'t': 'br', 'sym': text})
        elif code == 29:
            pop_to_bracket('(')
        elif code == 31:
            pop_to_bracket('[')
        elif code == 19:                                       # not is prefix, pops nothing
            push_op('not')
        elif code in BINARY:
            pop_ops(PRIO[text])
            push_op(text)
        elif code in (22, 32):                                 # := or = in the for header
            pop_ops(PRIO[':='])
            push_op(':=')
        elif code == 23:                                       # ¶
            pop_to_record()
            if stack and stack[-1]['t'] == 'if' and stack[-1]['phase'] == 'cond':
                m1 = fresh('m')
                emit('lab', m1)
                emit('jump', 'УПХ')
                stack[-1]['m'].append(m1)
                stack[-1]['phase'] = 'then'
        elif code == 11:                                       # if
            stack.append({'t': 'if', 'm': [], 'phase': 'cond'})
        elif code == 12:                                       # else
            pop_to_record()
            rec = stack[-1]
            m2 = fresh('m')
            emit('lab', m2)
            emit('jump', 'БП')
            define(rec['m'][0])
            rec['m'].append(m2)
            rec['phase'] = 'else'
        elif code == 13:                                       # endif
            pop_to_record()
            rec = stack.pop()
            define(rec['m'][1])
        elif code == 6:                                        # for
            stack.append({'t': 'for', 'var': toks[i + 1][1],
                          'm': [fresh('m'), fresh('m'), fresh('m')],
                          'r': [fresh('r'), fresh('r'), fresh('r')]})
        elif code == 7:                                        # to
            pop_to_record()
            m1, r = stack[-1]['m'][0], stack[-1]['r']
            emit('id', r[0]); emit('const', '1'); emit('op', ':=')    # r1 1 :=
            define(m1)                                                 # m1:
            emit('id', r[2])                                           # r3 <end value> :=
            push_op(':=')
        elif code == 8:                                        # step
            pop_to_record()
            emit('id', stack[-1]['r'][1])                              # r2 <step> :=
            push_op(':=')
        elif code == 9:                                        # do
            pop_to_record()
            rec = stack[-1]
            m1, m2, m3 = rec['m']
            r1, r2, r3 = rec['r']
            k = rec['var']
            for e in [('id', r1), ('const', '0'), ('op', '=='), ('lab', m2), ('jump', 'УПХ'),
                      ('id', k), ('id', k), ('id', r2), ('op', '+'), ('op', ':=')]:
                emit(*e)
            define(m2)
            for e in [('id', r1), ('const', '0'), ('op', ':='), ('id', k), ('id', r3), ('op', '-'),
                      ('id', r2), ('op', '*'), ('const', '0'), ('op', '<='), ('lab', m3), ('jump', 'УПХ')]:
                emit(*e)
        elif code == 10:                                       # next
            pop_to_record()
            rec = stack.pop()
            emit('lab', rec['m'][0])
            emit('jump', 'БП')
            define(rec['m'][2])
        steps.append((len(steps) + 1, shown, stack_text(stack), line(out[before:]), line(out)))
        if code == 4:
            break
        i += 1
    return out, labels, steps


def format_steps(steps, cumulative=False):
    head = 'RPN so far' if cumulative else 'Generated'
    rows = [f"{'#':>4} {'Lexeme':<12} {'Operator stack':<30} {head}"]
    for n, lex, st, delta, total in steps:
        rows.append(f"{n:>4} {lex:<12} {st:<30} {total if cumulative else delta}")
    return '\n'.join(rows)


def compile_text(text):
    """Full pipeline up to RPN. Returns (rpn, labels, steps, errors)."""
    tokens, idn, con, _, errors = lab3.analyze(text)
    if errors:
        return None, None, None, errors
    rpn, labels, steps = build(tokens)
    return rpn, labels, steps, []