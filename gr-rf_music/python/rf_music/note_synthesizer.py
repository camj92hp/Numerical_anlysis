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
    
    def __init__(self, max_freq: float = 10**6):
        gr.sync_block.__init__(self,
            name="note_synthesizer",
            in_sig=[np.float32],
            out_sig=[np.float32])
        
        self.max_freq = max_freq

    def work(self, input_items, output_items):
        freq = input_items[0]
        out = output_items[0]
        
        MAX_FREQ = self.max_freq
        bucket_size = MAX_FREQ/8

        # print(f"bucket num: {i + 1}, bucket min: {i * bucket_size}, bucket max: {(i+1) * bucket_size}")
        for j in range (len(input_items[0])):
            out[j] = (freq[j] // bucket_size) + 1
        return len(out)
            
