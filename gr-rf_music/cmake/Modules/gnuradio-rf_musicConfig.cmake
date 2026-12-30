find_package(PkgConfig)

PKG_CHECK_MODULES(PC_GR_RF_MUSIC gnuradio-rf_music)

FIND_PATH(
    GR_RF_MUSIC_INCLUDE_DIRS
    NAMES gnuradio/rf_music/api.h
    HINTS $ENV{RF_MUSIC_DIR}/include
        ${PC_RF_MUSIC_INCLUDEDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/include
          /usr/local/include
          /usr/include
)

FIND_LIBRARY(
    GR_RF_MUSIC_LIBRARIES
    NAMES gnuradio-rf_music
    HINTS $ENV{RF_MUSIC_DIR}/lib
        ${PC_RF_MUSIC_LIBDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/lib
          ${CMAKE_INSTALL_PREFIX}/lib64
          /usr/local/lib
          /usr/local/lib64
          /usr/lib
          /usr/lib64
          )

include("${CMAKE_CURRENT_LIST_DIR}/gnuradio-rf_musicTarget.cmake")

INCLUDE(FindPackageHandleStandardArgs)
FIND_PACKAGE_HANDLE_STANDARD_ARGS(GR_RF_MUSIC DEFAULT_MSG GR_RF_MUSIC_LIBRARIES GR_RF_MUSIC_INCLUDE_DIRS)
MARK_AS_ADVANCED(GR_RF_MUSIC_LIBRARIES GR_RF_MUSIC_INCLUDE_DIRS)
