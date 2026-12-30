#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2026 Nicole Schroeder.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#


import numpy as np
from gnuradio import gr
from enum import Enum

class note_synthesizer(gr.sync_block):
    """
    docstring for block note_synthesizer
    """

    class Note(Enum):
        C4 = 1
        D4 = 2
        E4 = 3
        G4 = 4
        A4 = 5
        C5 = 6
        D5 = 7
        E5 = 8
    
    def __init__(self, freq: int):
        gr.sync_block.__init__(self,
            name="note_synthesizer",
            in_sig=[np.int32],
            out_sig=[np.int32])
        
        self.freq = freq

    def work(self, input_items, output_items):
        freq = input_items[0]
        out = output_items[0]
        MAX_FREQ = 10**6
        bucket_size = MAX_FREQ/8
        buckets = []

        for i in range(8):
            buckets.append({"bucket_num": i, "min": i * bucket_size, "max": (i+1) * bucket_size})

        for b in buckets:
            if (freq >= b.min and freq < max):
                return b.bucket_num
            
        return 0
