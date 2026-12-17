#!/usr/bin/env python
# -*- coding: utf-8 -*-

from PyQt5 import QtGui, QtWidgets
from .mc_log_ui import MCLogUI
from .icon import get_icon

import gc
import signal
import sys


def run(*file_paths):
    app = QtWidgets.QApplication.instance()
    if app is None:
        app = QtWidgets.QApplication([])
    app.setWindowIcon(QtGui.QIcon(get_icon()))
    gui = MCLogUI()
    for fpath in file_paths:
        gui.load_csv(fpath, False)
    gui.showMaximized()

    def sigint_handler(*args):
        gui.close()

    previous_sigint_handler = signal.getsignal(signal.SIGINT)
    signal.signal(signal.SIGINT, sigint_handler)
    try:
        return app.exec_()
    finally:
        signal.signal(signal.SIGINT, previous_sigint_handler)
        gui = None
        # Release Qt/Python reference cycles before nanobind shuts down.
        gc.collect()


def main():
    sys.exit(run(*sys.argv[1:]))


if __name__ == "__main__":
    main()
