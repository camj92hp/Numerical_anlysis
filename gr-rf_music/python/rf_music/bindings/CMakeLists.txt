# Copyright 2020 Free Software Foundation, Inc.
#
# This file is part of GNU Radio
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

########################################################################
# Check if there is C++ code at all
########################################################################
if(NOT rf_music_sources)
    message(STATUS "No C++ sources... skipping python bindings")
    return()
endif(NOT rf_music_sources)

########################################################################
# Check for pygccxml
########################################################################
gr_python_check_module_raw("pygccxml" "import pygccxml" PYGCCXML_FOUND)

include(GrPybind)

########################################################################
# Python Bindings
########################################################################

list(APPEND rf_music_python_files python_bindings.cc)

gr_pybind_make_oot(rf_music ../../.. gr::rf_music "${rf_music_python_files}")

# copy bindings extension for use in QA test module
add_custom_command(
    TARGET rf_music_python
    POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy $<TARGET_FILE:rf_music_python>
            ${PROJECT_BINARY_DIR}/test_modules/gnuradio/rf_music/)

install(
    TARGETS rf_music_python
    DESTINATION ${GR_PYTHON_DIR}/gnuradio/rf_music
    COMPONENT pythonapi)
