#!/bin/bash
# add-voice.sh SILENT.mp4 MUSIC.wav VOICE OUT.mp4 : mix a voiceover in; the music drops while you speak. VOICE must start at 0:00 of the video.
set -e
ffmpeg -y -loglevel error -i "$1" -i "$2" -i "$3" -filter_complex "[2:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=80,afftdn=nf=-28,acompressor=threshold=-22dB:ratio=3:attack=8:release=160,loudnorm=I=-16:TP=-2,aresample=48000,apad,asplit[v][k];[1:a]volume=-3dB[m];[m][k]sidechaincompress=threshold=0.02:ratio=6:attack=60:release=700[d];[d][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$4"
