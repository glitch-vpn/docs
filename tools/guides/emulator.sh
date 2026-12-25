#!/usr/bin/env bash
# The recording's own emulators, kept in the work folder.  bash emulator.sh phone|tv
#   Its clipboard is reached at the port and 3000 (device.py).
#   Both are Android 13; phone: port 5590, tv: port 5586. Android's own television images give no root, which the
#   recording's certificate needs, so tv.py makes this one a television.
# ANDROID_HOME names the SDK, GUIDE_WORK the work folder, GUIDE_PORT another port. The image: sdkmanager
# "system-images;android-33;google_apis;x86_64"
kind=${1:?phone or tv}
work=${GUIDE_WORK:?the work folder}
export ANDROID_AVD_HOME="$work/avd"
image=system-images/android-33/google_apis/x86_64/ tag=google_apis
case $kind in
  phone) port=5590 width=1080 height=2160 density=420 keys=no ;;
  tv) port=5586 width=1920 height=1080 density=320 keys=yes ;;
esac
home="$ANDROID_AVD_HOME/$kind.avd"
if [ ! -d "$home" ]; then
  mkdir -p "$home"
  printf 'avd.ini.encoding=UTF-8\npath=%s\n' "$home" > "$ANDROID_AVD_HOME/$kind.ini"
  cat > "$home/config.ini" <<I
AvdId=$kind
abi.type=x86_64
disk.dataPartition.size=4G
hw.audioInput=no
hw.camera.back=none
hw.camera.front=none
hw.cpu.arch=x86_64
hw.cpu.ncore=4
hw.gpu.enabled=yes
hw.gpu.mode=host
hw.initialOrientation=$([ "$kind" = tv ] && echo landscape || echo portrait)
hw.keyboard=yes
hw.lcd.density=$density
hw.lcd.height=$height
hw.lcd.width=$width
hw.mainKeys=$keys
hw.ramSize=2048
image.sysdir.1=$image
skin.name=${width}x$height
skin.path=_no_skin
tag.id=$tag
vm.heapSize=256
I
fi
port=${GUIDE_PORT:-$port}
exec "$ANDROID_HOME/emulator/emulator" -avd "$kind" -port $port -grpc $((port + 3000)) -no-window -no-audio -no-snapshot -no-boot-anim -gpu "${GPU:-host}" "${@:2}"
