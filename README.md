# Text Histogram Generator

Turn comma- or whitespace-separated numeric samples into a terminal histogram with equal-width bins and scalable ASCII bars.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py text_histogram_generator.py "1, 2, 2, 3, 4, 8" --bins 4
Get-Content values.txt -Raw | py text_histogram_generator.py - --bins 8 --width 40
```

Values must be finite numbers. The maximum value is included in the last bin. For constant input, all samples appear in the first bin. Bin count is 1–100; maximum bar width is 1–200. Invalid or empty input returns exit code `2`.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
