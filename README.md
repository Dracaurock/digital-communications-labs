# Digital communications labs

Python simulations and lab measurements from the digital transmission course (module R305) of the second year of
my BUT in Networks & Telecommunications at IUT Auxerre, autumn 2024. The four labs follow the transmission chain
from the source to the channel:

| Folder | Topic | What is in it |
|---|---|---|
| `01-compression/` | Source coding | LZW compression of strings and of a full play, DCT tools for image compression |
| `02-linear-block-codes/` | Channel coding | Hamming (7,4) and Golay (24,12) encoders and syndrome decoders, BER measured in the lab |
| `03-line-coding/` | Baseband transmission | Oscilloscope captures of five line codes, NRZ transmission of an image through a noisy channel |
| `04-digital-modulation/` | Passband transmission | ASK, FSK, PSK, 4-ASK, 4-PSK, 16-PSK and 16-QAM: spectra, constellations, BER against noise |

The code is the code I wrote during the labs, kept as it was (comments and variable names are in French). The
known issues are listed in each section instead of being silently fixed.

## Requirements

Python 3 with `numpy`, `scipy` and `matplotlib`. Run each script from its own folder, since the input files are
opened by name:

```
cd 02-linear-block-codes
python codes_lineaires.py
```

Most scripts open several matplotlib windows one after the other: close one to get the next.

## 1. Compression (`01-compression/`)

### LZW on short strings

`compression_chaines.py` implements the LZW algorithm with the dictionary stored as a Python list. For a DNA-like
alphabet the dictionary starts with the four symbols `a`, `c`, `g`, `t`. The encoder reads the message one symbol
at a time, keeps the longest prefix already in the dictionary, outputs its index and adds the prefix plus the next
symbol as a new entry.

The compression ratio is computed as `1 - (number of output codes / number of input symbols)`, so it counts codes,
not bits. The script compares three inputs:

- a fixed 35-symbol example string;
- 1000 symbols drawn uniformly at random;
- 100 runs of a random symbol repeated 5 to 25 times.

The last two are random, so the ratios change on every run. The run-length input always compresses much better
than the uniform one, because LZW turns long repetitions into long dictionary entries.

### LZW on a text file

The second part starts the dictionary with the 256 single-byte characters and compresses Molière's *L'Avare*
(ISO-8859-1 text, line breaks removed). Here the ratio assumes each output code is stored on 16 bits against 8 bits
per input character. With my copy of the text the script prints a ratio of 54.46 %. It then looks up the names of
four characters of the play (Harpagon, Valère, Élise, Cléante) and prints the dictionary index where each name
ended up as a full entry.

The texts are not included. *L'Avare* is in the public domain: download the plain-text French version from
[Project Gutenberg](https://www.gutenberg.org) or [Wikisource](https://fr.wikisource.org), save it in ISO-8859-1
as `LAvare_iso.txt` next to the script. The lab also used *Candide* (Voltaire) and *Les Fleurs du mal*
(Baudelaire), which the script does not open.

### DCT image compression

`compression_images.py` holds the building blocks for JPEG-style compression: an orthonormal 2D DCT and its inverse
(`scipy.fftpack`, applied on rows then columns), a function that zeroes every coefficient below a threshold, a
function that counts the zeroed coefficients, and a PSNR function. The script loads `Maison.bmp`, a 512x512
grayscale test image given with the lab (not included), and prints its inverse DCT. The threshold sweep itself
(compress, count zeros, measure PSNR) is not written in this file.

To try it, any grayscale image works: change the file name on line 7, for example to `lune.png` (256x256, included).

### Known issues

- The dictionary is a list searched with `in` and `.index()`, so encoding is quadratic in the dictionary size.
- `compressed_taux` only defines the output size when there are fewer than 65 536 codes; a larger file raises an
  error.
- `compression_images.py` imports `scipy.misc`, which is deprecated in recent SciPy versions.

## 2. Linear block codes (`02-linear-block-codes/`)

### Encoding and decoding

`codes_lineaires.py` defines two systematic codes by their generator matrix `G = [I | P]`:

- Hamming (7,4): 4 data bits, 3 parity bits, corrects one error per block;
- extended Golay (24,12): 12 data bits, 12 parity bits, corrects up to three errors per block.

The parity-check matrix is built as `H = [Pᵀ | I]`. Decoding uses a syndrome table: the script computes the
syndrome `H·eᵀ mod 2` of every correctable error pattern `e` (the 7 single-bit patterns for Hamming, and all
24 + 276 + 2024 = 2324 patterns of one to three errors for Golay, in a 4096-entry table) and stores the pattern at
the index given by the syndrome bits. A received block is corrected by adding the pattern found for its syndrome.

The message is padded with zeros to a multiple of `k`, split into blocks and each block is multiplied by `G`
modulo 2. The test part draws a random 30-bit sequence, encodes it with both codes, flips one bit of the Hamming
stream and three bits of the Golay stream, then decodes both and prints every step.

### BER simulation

The second half sends random 0/1 messages through an additive white Gaussian noise channel (threshold at 0.5,
`sigma = sqrt(1 / (2·SNR))`, SNR from -5 to 15 dB) and plots the BER on a log scale next to a theoretical curve.
`test.py` is a later copy of the same file with 500-bit messages and a different theoretical expression
(`0.5·erfc(sqrt(SNR))` instead of `0.5·erfc(sqrt(SNR)/sqrt(2))`).

### Lab measurements

`Mesure_BER.xlsx` holds the BER measured in the telecom lab on a teaching board (board 3), without coding and with
the Hamming and Golay codes. The signal level is fixed at 0.59 V rms and the noise level goes from 0.133 V rms to
1.38 V rms. The SNR column is `10·log10(Vsignal² / Vnoise²)`.

![BER measured in the lab](02-linear-block-codes/ber_measurements.png)

Points where no error was counted cannot appear on a log scale and are left out. Around -5 dB the measured BER is
2.4·10⁻² without coding, 4.9·10⁻³ with Hamming and 4.3·10⁻⁴ with Golay. At -7.4 dB the three values are between
0.12 and 0.15: there are too many errors per block for the codes to correct. Both codes also lower the useful bit
rate (rate 4/7 for Hamming, 1/2 for Golay).

### Known issues

- The simulated BER loop does not call `decode_Hamming` or `decode_Golay`. `codes_lineaires.py` compares the
  message with the first bits of the noiseless encoded stream (comment: "assume correct decoding for
  simplicity"), and `test.py` with the first bits of the noisy encoded stream, which mixes data and parity bits.
  The "Hamming" and "Golay" simulated curves therefore do not measure the codes; the lab measurements above do.
- The SNR in the simulation is a signal-to-noise ratio on the 0/1 samples, not Eb/N0, and the two theoretical
  expressions do not match each other.

## 3. Line coding (`03-line-coding/`)

### Oscilloscope captures

In the lab, a training board generated a test bit sequence with five line codes. The captures are in `scope/`.
The cursors on the NRZ, Miller, Manchester and AMI captures measure a bit time of 400 µs (2.5 kbit/s).

| Code | Rule | Capture |
|---|---|---|
| NRZ | 0 at about -600 mV, 1 at about +600 mV | ![NRZ](03-line-coding/scope/nrz.png) |
| Manchester | a transition in the middle of every bit: rising for 0, falling for 1 | ![Manchester](03-line-coding/scope/manchester.png) |
| Miller | a transition in the middle of each 1, and between two consecutive 0s | ![Miller](03-line-coding/scope/miller.png) |
| AMI | 0 stays at 0 V, successive 1s alternate between +V and -V | ![AMI](03-line-coding/scope/ami.png) |
| MLT-3 | a 0 keeps the level, a 1 moves to the next level of the cycle +V, 0, -V, 0 | ![MLT-3](03-line-coding/scope/mlt3.png) |

### NRZ transmission of an image

`functions.py` turns a grayscale PNG into a stream of bits (8 bits per pixel), builds a polar NRZ signal (±1,
10 samples per bit at 10 kHz sampling), decodes it by sampling the middle of each bit with a threshold at 0, and
rebuilds the image. It also contains tools that the scripts here do not use: NRZ with a root-raised-cosine pulse
(roll-off 0.35, span of 2 symbols) and its decoder, a 10 Hz to 3 kHz Butterworth band-pass filter to model the
channel, a low-pass filter and a windowed FFT.

- `main.py` sends the 64x64 moon image `Lune_small.png` without noise and prints the BER (0) and the PSNR.
- `TestField.py` adds Gaussian noise with a standard deviation from 0.2 to 1.0, shows the received image for each
  level, then plots BER and PSNR against the noise level.

### Known issues

- `calcul_psnr` subtracts and squares the images as `uint8` arrays, so the error wraps around modulo 256 and the
  PSNR curve of `TestField.py` is wrong. Converting both arrays to float first would fix it.
- The NRZ signal is built with `np.concatenate` inside a loop, so `TestField.py` takes a few minutes.
- `convert_image_to_bytes` returns (rows, columns) under the names (width, height). It works here because the image
  is square.

## 4. Digital modulation (`04-digital-modulation/`)

These scripts use `ModulationsNumeriques.py`, the support module given with the lab handout.
(1 MHz sampling, 0.1 s, 50 kHz carrier, 5 kbaud random NRZ message) and provides the modulators and demodulators
used below: AM/ASK, two-frequency FSK, BPSK, an I/Q modulator and demodulator, 4-ASK, 4-PSK, 16-PSK (decision on the
phase angle) and 16-QAM (nearest constellation point), plus a Blackman-Harris FFT, a Butterworth low-pass filter,
Gaussian noise and BER.

`Exo.py` answers the handout questions in order:

1. spectrum of the NRZ message (0 to 25 kHz);
2. amplitude modulation and its spectrum around the 50 kHz carrier;
3. effect of a higher symbol rate (10 kbaud) on the occupied bandwidth;
4. low-pass filtering of the message before modulation, in time and frequency;
5. coherent demodulation (product with the carrier and low-pass filter) and BER between sent and received bits;
6. BER of ASK against the noise standard deviation (0.05 to 2.5), with and without filtering;
7. FSK spectrum;
8. PSK signal and spectrum;
9. BER of ASK and PSK against noise;
10. spectra of ASK and PSK with and without filtering;
11. I/Q demodulation, 4-ASK symbol decision and constellation;
12. 4-PSK: signal, spectrum and BER against noise;
13. 16-PSK: same study;
14. 16-QAM against 16-PSK: spectrum and BER.

`Modulationfinal.py` runs the real 4-ASK modulator of the support module and shows the signal and its spectrum
before and after a 5 kHz low-pass filter. `Modulation_AB.py` is a standalone version (1 kbit/s NRZ, 50 kHz cosine
carrier, 10 ms) with its own NRZ generator and FFT.

### Known issues

- Question 9 demodulates PSK like ASK and subtracts 1, so the demodulated levels are -2 and 0 and every bit is read
  as 0. The PSK curve stays at the proportion of ones in the message (about 0.5) whatever the noise.
- Question 6 applies the 5 kHz low-pass filter to the modulated 50 kHz signal instead of the message, which removes
  the carrier: the "with filtering" curve also stays near 0.5.
- In question 10 the spectra labelled "filtered" come from signals that were not filtered either: the filtered
  message of question 4 is never modulated.
- The curves labelled 4-ASK in questions 11 to 13 reuse the binary AM signal of question 2, not the output of
  `modulation_4_ASK` (only `Modulationfinal.py` uses it).
- In `Modulation_AB.py` the NRZ levels are ±1, so the signal called ASK is in fact antipodal, i.e. BPSK. The file
  also imports the support module even though it does not need it.
- The conclusions printed at the end of each question are text written during the lab, not values computed by
  the script, and some of them do not match what the buggy curves show.

## What is not included

The lab handouts, my written reports, the original BMP test images and the literary texts. The input images and
texts can be replaced by any grayscale image or any plain text (see each section).

## Author

Antoine Blondeau, now an embedded systems engineering student at ENSTA.
