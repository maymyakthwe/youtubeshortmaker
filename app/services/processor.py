import subprocess


def process_video(input_path: str, output_path: str):
    command = [
        "ffmpeg",
        "-i",
        input_path,
        "-t",
        "60",
        "-vf",
        "scale=1080:1920,setsar=1",
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-c:a",
        "aac",
        "-y",
        output_path,
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)

    if result.returncode != 0:
        raise Exception("FFmpeg failed")
