import re

KEYWORDS = {
    "program": 1,
    "var": 2,
    "begin": 3,
    "end.": 4,
    "real": 5,
    "for": 6,
    "to": 7,
    "step": 8,
    "do": 9,
    "next": 10,
    "if": 11,
    "else": 12,
    "endif": 13,
    "goto": 14,
    "read": 15,
    "write": 16,
    "or": 17,
    "and": 18,
    "not": 19,
}
SINGLE = {
    ",": 20,
    ":": 21,
    "+": 24,
    "-": 25,
    "*": 26,
    "/": 27,
    "(": 28,
    ")": 29,
    "[": 30,
    "]": 31,
    "=": 32,
    "<": 35,
    ">": 36,
}
DOUBLE = {":=": 22, "==": 33, "!=": 34, "<=": 37, ">=": 38}
NEWLINE, ID, CONST = 23, 39, 40


def scan(text, semantic=True):
    """Returns (tokens, IDN, CON, errors). Token = (line, text, code, index)."""
    tokens, idn, con, errors = [], [], [], []

    def word(w, n):  # classify the accumulated string
        if w in KEYWORDS:
            tokens.append((n, w, KEYWORDS[w], ""))
        elif re.fullmatch(r"[a-z][a-z0-9]*", w):
            if w not in idn:
                idn.append(w)
            tokens.append((n, w, ID, f"IDN[{idn.index(w) + 1}]"))
        elif re.fullmatch(r"[0-9]+\.?[0-9]*|\.[0-9]+", w):
            if w not in con:
                con.append(w)
            tokens.append((n, w, CONST, f"CON[{con.index(w) + 1}]"))
        else:
            errors.append((n, f"invalid lexeme «{w}»"))

    for n, line in enumerate(text.split("\n"), 1):
        line += " "  # so that the last word of the line is also finished
        buf, i = "", 0
        while i < len(line):
            c = line[i]
            if "a" <= c <= "z" or c in "0123456789.":  # lexeme character -> buffer
                buf += c
                i += 1
                continue
            if buf:  # delimiter found
                word(buf, n)
                buf = ""
            if c in " \t\r¶":  # insignificant delimiters
                pass
            elif line[i : i + 2] in DOUBLE:  # two-character delimiters
                tokens.append((n, line[i : i + 2], DOUBLE[line[i : i + 2]], ""))
                i += 1
            elif c in SINGLE:  # single-character delimiters
                tokens.append((n, c, SINGLE[c], ""))
            elif c == "!":
                errors.append((n, "symbol «!» is allowed only as part of «!=»"))
            else:
                errors.append((n, f"illegal symbol «{c}»"))
            i += 1
        if tokens and tokens[-1][2] != NEWLINE:  # end of line = delimiter ¶
            tokens.append((n, "¶", NEWLINE, ""))
    if len(tokens) > 1 and tokens[-1][2] == NEWLINE and tokens[-2][2] == 4:
        tokens.pop()  # no line break after end.
    if semantic:
        check(tokens, errors)
    errors.sort(key=lambda e: e[0])
    return tokens, idn, con, errors


def check(tokens, errors):
    """Header «program <id> var <id>{, <id>} : real» and declaration of identifiers."""
    head = []
    for t in tokens:  # first line of the program
        if t[2] == NEWLINE:
            break
        head.append(t)
    if not head:
        return
    codes = " ".join(str(t[2]) for t in head)
    if not re.fullmatch(r"1 39 2 39( 20 39)* 21 5", codes):
        m = re.fullmatch(r"(1 39 2 39(?: 20 39)* 21)(?: .*)?", codes)
        tail = head[len(m.group(1).split()) :] if m else []
        if m and not tail:
            msg = "«real» expected after «:»"
        elif m and tail[0][2] == 5:
            msg = "extra lexemes after «real»"
        elif m:
            msg = f"«real» expected after «:», found «{tail[0][1]}»"
        else:
            msg = "header must be: program <id> var <id>{, <id>} : real"
        errors.append((head[0][0], msg))

    declared = {t[1] for t in head[3:] if t[2] == ID}  # declared variables
    body = tokens[len(head) + 1 :]
    labels = {
        body[i][1]
        for i in range(len(body) - 1)
        if body[i][2] == ID and body[i + 1][2] == 21
    }
    for i, t in enumerate(body):
        if t[2] != ID or (i + 1 < len(body) and body[i + 1][2] == 21):
            continue
        if i > 0 and body[i - 1][2] == 14:  # goto <label>
            if t[1] not in labels:
                errors.append((t[0], f"goto to an undefined label «{t[1]}»"))
        elif t[1] not in declared:
            errors.append((t[0], f"undeclared identifier «{t[1]}»"))


SAMPLE_OK = """program t var i, s : real
begin
    s := 0
    for i = 1 to 2 step 1 do
        if i > 1
            goto e
        else
            s := s + i
        endif
    next
    e: write(s)
end.
"""

SAMPLE_BAD = """program bad var x, y : real
begin
    x := 3.4.5
    y := x + 12abc
    read(z)
    x := x @ 2
    x ! y
    Y := 1
end.
"""


def main():
    import tkinter as tk
    from tkinter import ttk, filedialog

    root = tk.Tk()
    root.title("Lab 2. Scanner")
    root.geometry("1200x600")

    left = tk.Frame(root)
    left.pack(side="left", fill="y", padx=6, pady=6)
    src = tk.Text(left, width=46, font=("Consolas", 11))
    src.pack(fill="both", expand=True)
    src.insert("1.0", SAMPLE_OK)

    right = tk.Frame(root)
    right.pack(side="left", fill="both", expand=True, padx=(0, 6), pady=6)
    cols = (("Line", 60), ("Lexeme", 130), ("Code", 60), ("Index", 90))
    tree = ttk.Treeview(right, columns=[c for c, _ in cols], show="headings")
    for c, w in cols:
        tree.heading(c, text=c)
        tree.column(c, width=w)
    tree.pack(fill="both", expand=True)
    info = tk.Text(right, height=11, font=("Consolas", 11))
    info.pack(fill="x", pady=(6, 0))

    def run():
        tokens, idn, con, errors = scan(src.get("1.0", "end"))
        tree.delete(*tree.get_children())
        for t in tokens:
            tree.insert("", "end", values=t)
        info.delete("1.0", "end")
        info.insert(
            "end", "IDN: " + ", ".join(f"{k}:{v}" for k, v in enumerate(idn, 1)) + "\n"
        )
        info.insert(
            "end", "CON: " + ", ".join(f"{k}:{v}" for k, v in enumerate(con, 1)) + "\n"
        )
        info.insert("end", "\nErrors:\n" if errors else "\nNo errors\n")
        for n, msg in errors:
            info.insert("end", f"  line {n}: {msg}\n")

    def load(content):
        src.delete("1.0", "end")
        src.insert("1.0", content)
        run()

    def open_file():
        path = filedialog.askopenfilename()
        if path:
            load(open(path, encoding="utf-8", errors="replace").read())

    bar = tk.Frame(left)
    bar.pack(fill="x", pady=(6, 0))
    for caption, cmd in (
        ("Scan", run),
        ("Open file", open_file),
        ("Example without errors", lambda: load(SAMPLE_OK)),
        ("Example with errors", lambda: load(SAMPLE_BAD)),
    ):
        tk.Button(bar, text=caption, command=cmd).pack(side="left", padx=(0, 6))

    run()
    root.mainloop()


if __name__ == "__main__":
    main()
