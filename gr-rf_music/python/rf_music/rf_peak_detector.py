#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2026 camberly hernandez.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#


import numpy as np
from gnuradio import gr

class rf_peak_detector(gr.sync_block):
    """
    docstring for block rf_peak_detector
    """
    def __init__(self, fft_size=1024, threshold_factor=5.0):
        gr.sync_block.__init__(self,
            name="rf_peak_detector",
            in_sig=[(np.float32,fft_size) ],
            out_sig=[(np.float32, fft_size)]
        )
        self.fft_size=fft_size
        self.threshold_factor=threshold_factor
            


    def work(self, input_items, output_items):
        in0 = input_items[0]
        out = output_items[0]
        # <+signal processing here+>
        # <+signal processing here+>
        #out[:] = in0
        for i in range (len(in0)):
            frame=in0[i] #pick one frames (depending of what gnu gives you)
            noise_floor = np.median(frame) #pick the median of each frames
            threshold = noise_floor*self.threshold_factor

            #you go throuch each values in the frame and if is bellow the treshoold you set
            #it to 0, it means is just backgrouwnd noise.
            out[i] = np.where(frame > threshold, frame, 0.0) 
        return len(output_items[0])
