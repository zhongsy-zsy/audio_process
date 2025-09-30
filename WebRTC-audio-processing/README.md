# MAC WebRTC AEC AGC ANC NS示例

1. 编译对应webrtc-audio-process

>  ./autogen.sh
>
> ./configure
>
> make clean
>
> make -j32

2. 将编译好的库cp到对应编译目录

>  cp webrtc-audio-processing/webrtc/modules/audio_processing/.libs/libwebrtc_audio_processing.dylib webrtc-audio-processing/release/lib
>
> cp webrtc-audio-processing/webrtc/modules/audio_processing/.libs/libwebrtc_audio_processing.1.dylib webrtc-audio-processing/release/lib

3. 编译工程项目

```
bash run.sh
```

4. 运行，目前没有知道办法指定依赖库路径所以请执行前进行install_name修改

>  install_name_tool -change /usr/local/lib/libwebrtc_audio_processing.1.dylib /Users/zhongshenyou/Documents/Code/learn/WebRTC-audio-processing/bin/libwebrtc_audio_processing.1.dylib /Users/zhongshenyou/Documents/Code/learn/WebRTC-audio-processing/bin/audio_proc_test
>
> install_name_tool -change /usr/local/lib/libwebrtc_audio_processing.1.dylib /Users/zhongshenyou/Documents/Code/learn/WebRTC-audio-processing/bin/libwebrtc_audio_processing.1.dylib /Users/zhongshenyou/Documents/Code/learn/WebRTC-audio-processing/bin/webrtc-audio-process

最后执行可执行文件：

>  ./bin/audio_proc_test -i ./bin/n.wav -ir ./bin/n.wav -o ./bin/output_test
