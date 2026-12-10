#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2026 camberly hernandez.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from gnuradio import gr, gr_unittest, blocks
from gnuradio.rf_music import rf_peak_detector

class qa_rf_peak_detector(gr_unittest.TestCase):
    def setUp(self):
        self.tb = gr.top_block()

    def tearDown(self):
        self.tb = None

    def test_removes_noise_keeps_spike(self):
        # Fake 8-bin spectrum: background noise ~1.0, one big spike of 10.0
        fft_size = 8
        src_data = [1.0, 1.0, 1.0, 10.0, 1.0, 1.0, 1.0, 1.0]
        expected = [0.0, 0.0, 0.0, 10.0, 0.0, 0.0, 0.0, 0.0]

        # Build mini flowgraph: Vector Source -> Your Block -> Vector Sink
        src = blocks.vector_source_f(src_data, repeat=False, vlen=fft_size)
        detector = rf_peak_detector(fft_size=fft_size, threshold_factor=5.0)
        dst = blocks.vector_sink_f(vlen=fft_size)

        self.tb.connect(src, detector, dst)
        self.tb.run()

        result = dst.data()
        self.assertFloatTuplesAlmostEqual(expected, result, 5)

if __name__ == '__main__':
    gr_unittest.run(qa_rf_peak_detector)