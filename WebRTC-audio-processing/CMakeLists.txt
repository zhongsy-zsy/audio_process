cmake_minimum_required(VERSION 3.7)
project(webrtc_examples)
set (webrtc_examples_VERSION_MAJAR 1)
set (webrtc_examples_VERSION_MINOR 0)

if(NOT CMAKE_BUILD_TYPE)
    message("build debug")
    set(CMAKE_BUILD_TYPE Debug CACHE STRING "Choose the type of build" FORCE)
endif()


add_definitions(-std=c++11 -static
        -DWEBRTC_POSIX=1
        -DWEBRTC_AUDIO_PROCESSING_ONLY_BUILD=1)

include_directories (webrtc-audio-processing/release/include/webrtc_audio_processing)
include_directories (webrtc-audio-processing)
include_directories (src/test)
link_directories(webrtc-audio-processing/release/lib)
link_libraries(webrtc_audio_processing)

set(CMAKE_BUILD_RPATH "/Users/zhongshenyou/Documents/Code/learn/WebRTC-audio-processing/bin")
set(CMAKE_INSTALL_RPATH "/Users/zhongshenyou/Documents/Code/learn/WebRTC-audio-processing/bin")


add_executable(webrtc-audio-process src/webrtc_audio_processing.cc)

add_executable(audio_proc_test src/test/process_test.cc src/test/test_utils.cc)


