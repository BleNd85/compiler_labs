import lab2
import lab4


class RunError(Exception):
    pass


def fmt(v):
    return str(int(v)) if v == int(v) and abs(v) < 1e15 else f'{v:.10g}'


def show_item(x):
    if isinstance(x, tuple):
        return x[1]
    return fmt(x)


def run(rpn, labels, read_fn, max_steps=1000000):
    """Executes RPN. read_fn(name) -> float. Returns (output, memory, steps).
    Step = (no., operand stack, remaining RPN, comment). Runtime errors raise RunError."""
    mem, stack, out, steps = {}, [], [], []
    ip = 0

    def val(x):
        if isinstance(x, tuple):
            if x[0] != 'addr':
                raise RunError('a value was expected, but the stack holds a label')
            if x[1] not in mem:
                raise RunError(f'variable «{x[1]}» has no value')
            return mem[x[1]]
        return x

    def pop():
        if not stack:
            raise RunError('operand stack is empty: error in RPN')
        return stack.pop()

    arith = {'+': lambda a, b: a + b, '-': lambda a, b: a - b, '*': lambda a, b: a * b}
    rel = {'==': lambda a, b: a == b, '!=': lambda a, b: a != b, '<': lambda a, b: a < b,
           '>': lambda a, b: a > b, '<=': lambda a, b: a <= b, '>=': lambda a, b: a >= b}

    while ip < len(rpn):
        if len(steps) >= max_steps:
            raise RunError('step limit exceeded: possible infinite loop')
        kind, text = rpn[ip]
        ip += 1
        if kind == 'id':
            stack.append(('addr', text))
            note = f'address of variable {text} pushed'
        elif kind == 'const':
            stack.append(float(text))
            note = f'constant {text} pushed'
        elif kind == 'lab':
            stack.append(('lab', text))
            note = f'label {text} pushed'
        elif kind == 'def':
            note = f'label {text}: (nothing is executed)'
        elif kind == 'op' and text == ':=':
            b = val(pop())
            a = pop()
            if not (isinstance(a, tuple) and a[0] == 'addr'):
                raise RunError('a variable must stand to the left of «:=»')
            mem[a[1]] = b
            note = f'{a[1]} := {fmt(b)}'
        elif kind == 'op' and text == 'not':
            a = val(pop())
            stack.append(0.0 if a != 0 else 1.0)
            note = f'not {fmt(a)} = {fmt(stack[-1])}'
        elif kind == 'op':
            b = val(pop())
            a = val(pop())
            if text in arith:
                r = arith[text](a, b)
            elif text == '/':
                if b == 0:
                    raise RunError('division by zero')
                r = a / b
            elif text in rel:
                r = 1.0 if rel[text](a, b) else 0.0
            elif text == 'and':
                r = 1.0 if (a != 0 and b != 0) else 0.0
            elif text == 'or':
                r = 1.0 if (a != 0 or b != 0) else 0.0
            else:
                raise RunError(f'unknown operation {text}')
            stack.append(r)
            note = f'{fmt(a)} {text} {fmt(b)} = {fmt(r)}'
        elif kind == 'io' and text == 'read':
            a = pop()
            try:
                mem[a[1]] = read_fn(a[1])
            except ValueError:
                raise RunError(f'a non-number was entered for variable «{a[1]}»')
            note = f'entered {a[1]} = {fmt(mem[a[1]])}'
        elif kind == 'io':
            v = val(pop())
            out.append(fmt(v))
            note = f'printed {fmt(v)}'
        elif kind == 'jump' and text == 'БП':
            ip = labels[pop()[1]]
            note = f'unconditional jump to position {ip + 1}'
        elif kind == 'jump':
            m = pop()[1]
            c = val(pop())
            if c == 0:
                ip = labels[m]
                note = f'condition is false, jump to {m} (position {ip + 1})'
            else:
                note = 'condition is true, no jump'
        else:
            raise RunError(f'unknown RPN element {kind} {text}')
        rest = lab4.line(rpn[ip:])
        steps.append((len(steps) + 1, ' '.join(show_item(x) for x in stack), rest, note))
    return out, mem, steps


def format_steps(steps):
    rows = [f"{'#':>4} {'Operand stack':<22} {'Remaining RPN':<52} Comment"]
    for n, st, rest, note in steps:
        rows.append(f"{n:>4} {st:<22} {rest:<52} {note}")
    return '\n'.join(rows)


def execute(text, read_fn):
    """Full pipeline: analysis -> RPN -> execution. Returns (output, memory, steps, errors)."""
    rpn, labels, _, errors = lab4.compile_text(text)
    if errors:
        return [], {}, [], errors
    try:
        out, mem, steps = run(rpn, labels, read_fn)
    except RunError as e:
        return [], {}, [], [(0, f'runtime error: {e}')]
    return out, mem, steps, []