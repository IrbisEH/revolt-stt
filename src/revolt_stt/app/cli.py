import sys
import ffmpeg
import tempfile
from pathlib import Path
from faster_whisper import WhisperModel



def extract_normalized_wav(input_file: Path, output_file: Path) -> None:
    (
        ffmpeg
        .input(str(input_file))
        .output(
            str(output_file),
            vn=None,
            ac=1,
            ar=16000,
            acodec="pcm_s16le",
            af="loudnorm=I=-16:TP=-1.5:LRA=11"
        )
        .overwrite_output()
        .run(quiet=True)
    )

def transcribe_wav(wav_file: Path, lang: str = "ru", model_name: str = "small") -> str:
    model = WhisperModel(
        model_name,
        device="cuda",
        compute_type="float32"
    )
    segments, info = model.transcribe(str(wav_file), language=lang)

    parts: list[str] = []
    for seg in segments:
        parts.append(seg.text.strip())

    return "\n".join(parts)

def main() -> int:
    args = sys.argv[1:]

    if len(args) != 1:
        raise SystemExit("Error: incorrect number of arguments")

    source_file = Path(args[0])
    target_file = source_file.with_suffix(".txt")

    if not source_file.exists():
        raise SystemExit(f"Error: file not found: {source_file}")

    with tempfile.TemporaryDirectory() as tmpdir:
        wav_file = Path(tmpdir) / f"{source_file.stem}.wav"

        print("Extracting wav...")
        extract_normalized_wav(source_file, wav_file)

        print("Transcribing wav...")
        text = transcribe_wav(wav_file, model_name="medium")

        with open(target_file, "w") as f:
            f.write(text)

    return 0
