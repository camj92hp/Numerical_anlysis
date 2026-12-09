#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2026 camberly hernandez.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#


import numpy
from gnuradio import gr

class rf_peak_detector(gr.sync_block):
    """
    docstring for block rf_peak_detector
    """
    def __init__(self, fft_size=1024, threshold_factor=5.0):
        gr.sync_block.__init__(self,
            name="rf_peak_detector",
            in_sig=[<+numpy.float32+>, ],
            out_sig=[<+numpy.float32+>, ])


    def work(self, input_items, output_items):
        in0 = input_items[0]
        out = output_items[0]
        # <+signal processing here+>
        out[:] = in0
        return len(output_items[0])
