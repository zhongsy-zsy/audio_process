

import sys
sys.path.append("/Users/zhongshenyou/Documents/Code/learn/python-webrtc-audio-processing")
import src
from src import AP
# import AP
# from webrtc_audio_processing import AP


def test_ns():
    print("1")
    ap = AP(enable_ns=True)
    print("2")
    ap.set_ns_level(1)
    ap.set_stream_format(16000, 1)

    chunk = b'\0\0' * 1600
    for _ in range(16):
        out = ap.process_stream(chunk)

test_ns()