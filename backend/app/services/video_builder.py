from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
from pathlib import Path


def create_video(images, audio):

    output = "../storage/video/CreatorOS_Reel.mp4"

    Path("../storage/video").mkdir(
        parents=True,
        exist_ok=True
    )

    clips = []

    duration = 5

    for image in images:

        clip = (
            ImageClip(image)
            .with_duration(duration)
        )

        clips.append(clip)


    video = concatenate_videoclips(
        clips,
        method="compose"
    )


    audio_clip = AudioFileClip(audio)

    video = video.with_audio(
        audio_clip
    )


    video.write_videofile(
        output,
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )


    return output
