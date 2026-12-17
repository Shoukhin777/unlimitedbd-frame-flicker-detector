# UnlimitedBD Frame Flicker Detector

Created and owned by Shoukhin.

Detect short alternating luminance excursions across decoded video frames and distinguish them from simple sustained brightness changes.

## Quick start

Python 3.10+; no third-party Python packages.

~~~sh
python tool.py example.json
python tool.py --media LOCAL_FILE
python -m unittest -v
~~~

See [example.json](example.json) for the synthetic input schema and configurable thresholds. Exit code 0 means the input was processed, not that a release has been approved. Exit code 2 means invalid input or analysis unavailable.

## Scope and limitations

Native decoded frame order at 32x32 grayscale; detects global short brightness reversals, not all local flicker, and may flag intentional flashes. Review candidates are not photosensitivity safety certification.

Media mode uses only trusted local files up to 512 MiB, installed FFmpeg/FFprobe, and bounded sample windows (generally first 30 seconds; native frames capped at 1800). No video upload or modification. External FFmpeg distribution licenses apply.

This is an original standalone community implementation. It contains no production credentials, private deployment data or third-party media. Synthetic fixture generation is included where applicable. Local tests do not certify live production, subjective media quality or external services.

## Search topics

#FlickerDetection #VideoQuality #Ffmpeg #ImageAnalysis #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
