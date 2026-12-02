import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk, filedialog

import lab2
import lab3
import lab4


def main():
    root = tk.Tk()
    root.title("Lab 4. RPN")
    root.geometry("1200x600")

    left = tk.Frame(root)
    left.pack(side="left", fill="y", padx=6, pady=6)
    src = tk.Text(left, width=46, font=("Consolas", 11))
    src.pack(fill="both", expand=True)
    src.insert("1.0", lab2.SAMPLE_OK)

    right = tk.Frame(root)
    right.pack(side="left", fill="both", expand=True, padx=(0, 6), pady=6)
    nb = ttk.Notebook(right)
    nb.pack(fill="both", expand=True)
    trees, widths = {}, {}
    font = tkfont.nametofont("TkDefaultFont")
    specs = (
        (
            "lex",
            "Lab 2. Lexemes",
            (("Line", 60), ("Lexeme", 130), ("Code", 60), ("Index", 90)),
        ),
        (
            "syn",
            "Lab 3. PDA",
            (
                ("#", 50),
                ("Lexeme", 120),
                ("State", 60),
                ("Action", 360),
                ("Stack", 160),
            ),
        ),
        (
            "pol",
            "Lab 4. RPN",
            (("#", 50), ("Lexeme", 100), ("Operator stack", 220), ("RPN", 420)),
        ),
    )
    for key, title, cols in specs:
        frame = tk.Frame(nb)
        nb.add(frame, text=title)
        tree = ttk.Treeview(frame, columns=[c for c, _ in cols], show="headings")
        for c, w in cols:
            tree.heading(c, text=c)
            tree.column(c, width=w, stretch=False)
        ysb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        xsb = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=ysb.set, xscrollcommand=xsb.set)
        ysb.pack(side="right", fill="y")
        xsb.pack(side="bottom", fill="x")
        tree.pack(fill="both", expand=True)
        trees[key] = tree
        widths[key] = cols
    info = tk.Text(right, height=11, font=("Consolas", 11))
    info.pack(fill="x", pady=(6, 0))

    session = {
        "text": None,
        "idn": [],
        "con": [],
        "steps": [],
        "psteps": [],
        "errors": [],
        "shown": 0,
    }

    def fill(key, rows, see_last=False):
        tree = trees[key]
        tree.delete(*tree.get_children())
        for r in rows:
            tree.insert("", "end", values=r)
        for i, (c, w) in enumerate(widths[key]):
            need = max([font.measure(str(r[i])) for r in rows] + [0]) + 20
            tree.column(c, width=max(w, need))
        children = tree.get_children()
        if see_last and children:
            tree.see(children[-1])

    def show_info(idn, con, errors, rpn=None, status=None):
        info.delete("1.0", "end")
        info.insert(
            "end", "IDN: " + ", ".join(f"{k}:{v}" for k, v in enumerate(idn, 1)) + "\n"
        )
        info.insert(
            "end", "CON: " + ", ".join(f"{k}:{v}" for k, v in enumerate(con, 1)) + "\n"
        )
        if rpn:
            info.insert("end", "\nRPN: " + rpn + "\n")
        if status:
            info.insert("end", "\n" + status + "\n")
            return
        info.insert("end", "\nErrors:\n" if errors else "\nNo errors\n")
        for n, msg in errors:
            info.insert("end", f"  line {n}: {msg}\n")

    def lexemes():
        tokens, idn, con, errors = lab2.scan(src.get("1.0", "end"))
        fill("lex", tokens)
        fill("syn", [])
        fill("pol", [])
        session["text"] = None
        show_info(idn, con, errors)
        nb.select(0)

    def load_session():
        text = src.get("1.0", "end")
        tokens, idn, con, steps, errors = lab3.analyze(text)
        psteps = [] if errors else lab4.build(tokens)[2]
        session.update(
            text=text,
            idn=idn,
            con=con,
            steps=steps,
            psteps=psteps,
            errors=errors,
            shown=0,
        )
        fill("lex", tokens)

    def render():
        steps, psteps, shown = session["steps"], session["psteps"], session["shown"]
        fill(
            "syn",
            [
                (n, lexeme, state, action, " ".join(map(str, stack)))
                for n, lexeme, state, action, stack in steps
            ],
        )
        fill(
            "pol",
            [
                (n, lexeme, stack, total)
                for n, lexeme, stack, delta, total in psteps[:shown]
            ],
            True,
        )
        rpn = psteps[shown - 1][4] if shown else ""
        status = f"Step {shown} of {len(psteps)}" if shown < len(psteps) else None
        show_info(session["idn"], session["con"], session["errors"], rpn, status)
        nb.select(2 if psteps else 1 if steps else 0)

    def parse():
        load_session()
        fill(
            "syn",
            [
                (n, lexeme, state, action, " ".join(map(str, stack)))
                for n, lexeme, state, action, stack in session["steps"]
            ],
        )
        fill("pol", [])
        show_info(session["idn"], session["con"], session["errors"])
        nb.select(1 if session["steps"] else 0)

    def build():
        load_session()
        session["shown"] = len(session["psteps"])
        render()

    def step():
        finished = session["shown"] >= len(session["psteps"])
        if session["text"] != src.get("1.0", "end") or finished:
            load_session()
        if session["shown"] < len(session["psteps"]):
            session["shown"] += 1
        render()

    def load(content):
        src.delete("1.0", "end")
        src.insert("1.0", content)
        build()

    def open_file():
        path = filedialog.askopenfilename()
        if path:
            load(open(path, encoding="utf-8", errors="replace").read())

    bar = tk.Frame(left)
    bar.pack(fill="x", pady=(6, 0))
    for caption, cmd in (
        ("Lexemes", lexemes),
        ("Parse", parse),
        ("RPN", build),
        ("Step", step),
    ):
        tk.Button(bar, text=caption, command=cmd).pack(side="left", padx=(0, 6))
    bar2 = tk.Frame(left)
    bar2.pack(fill="x", pady=(6, 0))
    for caption, cmd in (
        ("Open file", open_file),
        ("Example without errors", lambda: load(lab2.SAMPLE_OK)),
        ("Example with errors", lambda: load(lab2.SAMPLE_BAD)),
    ):
        tk.Button(bar2, text=caption, command=cmd).pack(side="left", padx=(0, 6))

    build()
    root.mainloop()


if __name__ == "__main__":
    main()
