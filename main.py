from moviepy import VideoFileClip, TextClip, CompositeVideoClip
# Load file example.mp4 and keep only the subclip from 00:00:10 to 00:00:25
# Reduce the audio volume to 80% of its original volume

clip = (
    VideoFileClip("samplevideo.mp4")
    .subclipped(10, 25)
    .with_volume_scaled(0.8)
)
W, H = clip.w, clip.h

# Generate a text clip. You can customize the font, color, etc.
txt_clip = TextClip(
    font=r"C:\Windows\Fonts\Arial.ttf",
    text="Nice Cartoon! - UD",
    font_size=int(H*0.09),
    color='black',
    size=(int(W*0.9), int(H*0.2)),
    method="caption"
).with_duration(15).with_position(("center", "center"))

# Overlay the text clip on the first video clip
final_video = CompositeVideoClip([clip, txt_clip])
final_video.write_videofile("CuttingVideo.mp4")