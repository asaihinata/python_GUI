from tkinter import Scale as tkscale

from sgg._models import _do_func, _setDefaultValues2

__all__ = ("Scale",)


class Scale(tkscale):
    def __init__(self, master=None, **kw):
        super().__init__(
            master,
            command=lambda _: _do_func(kw["command"]),
            **_setDefaultValues2(kw, {"command"}),
        )

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        cnf.update(kw)
        if "command" in cnf:
            super().configure(
                command=lambda x=cnf["command"]: _do_func(x),
                **_setDefaultValues2(cnf, {"variable", "command", "group"}),
            )
        else:
            super().configure(
                **_setDefaultValues2(cnf, {"variable", "group"}),
            )

    config = configure
