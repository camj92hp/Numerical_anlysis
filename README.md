# Numerical_anlysis
```markdown
# Multi-Band RF Spectrum-to-Music Synthesizer

A GNU Radio Out-of-Tree (OOT) project (`gr-rf_music`) that captures live radio waves via RTL-SDR (FM stations, aircraft telemetry, smart devices) or replays recorded Shinkansen IQ signals, detects real energy spikes above the background noise floor, and maps active frequency bins into an 8-note pentatonic melody (`C, D, E, G, A, C, D, E`).

---

## Repository Structure

```text
Numerical_anlysis/
├── gr-rf_music/                   # Custom GNU Radio OOT module
│   ├── python/rf_music/
│   │   ├── rf_peak_detector.py    # Filters noise floor & isolates real RF spikes
│   │   └── note_synthesizer.py    # Maps active frequency bins to audio sine waves
│   ├── grc/                       # GNU Radio Companion block definitions (.block.yml)
│   └── examples/                  # Standalone test flowgraphs for individual stages
├── flowgraphs/
│   └── final-project.grc          # Main end-to-end GNU Radio Companion flowgraph
├── data/
│   └── .gitkeep                   # Local folder for recorded .iq/.raw files (git-ignored)
└── README.md

```

---

## Signal Processing Pipeline

1. **Soapy RTLSDR Source / File Source:** Captures live complex IQ samples from the RTL-SDR antenna (`2.048 MSps`) or replays a saved Shinkansen recording.
2. **Stream to Vector $\rightarrow$ FFT $\rightarrow$ Complex to Mag²:** Splits the incoming signal into `1024`-bin power spectrum vectors.
3. **`rf_peak_detector` (Custom Block):** Calculates the median noise floor per frame and zeroes out any bin below `threshold_factor * median`.
4. **`note_synthesizer` (Custom Block):** Maps active spike bin indices modulo 8 to the pentatonic scale (`C, D, E, G, A, C, D, E`) and generates phase-continuous `48 kHz` audio sine waves.
5. **Audio Sink:** Plays the synthesized melody through the system speakers.

---

## Installation & Build Instructions

A `.grc` flowgraph does not embed custom Python blocks inside itself—every machine must build and install `gr-rf_music` locally before opening `flowgraphs/final-project.grc`.

### 1. macOS (Partner Setup)

#### Option A: Using Conda / `radioconda` (Recommended)

```bash
# 1. Activate your GNU Radio conda environment
conda activate radioconda

# 2. Clone the repository and switch to the active branch
git clone -b setup/clean-oot-structure [https://github.com/camj92hp/Numerical_anlysis.git](https://github.com/camj92hp/Numerical_anlysis.git)
cd Numerical_anlysis/gr-rf_music

# 3. Build and install into your Conda environment
mkdir -p build && cd build
cmake -DCMAKE_INSTALL_PREFIX="$CONDA_PREFIX" ..
make -j4
make install

# 4. Verify the block imports cleanly
python3 -c "from gnuradio import rf_music; print(rf_music.rf_peak_detector)"

```

#### Option B: Using Homebrew GNU Radio

```bash
git clone -b setup/clean-oot-structure [https://github.com/camj92hp/Numerical_anlysis.git](https://github.com/camj92hp/Numerical_anlysis.git)
cd Numerical_anlysis/gr-rf_music

mkdir -p build && cd build
cmake -DCMAKE_INSTALL_PREFIX="$(brew --prefix)" ..
make -j4
make install

python3 -c "from gnuradio import rf_music; print(rf_music.rf_peak_detector)"

```

---

### 2. Windows (`radioconda` Prompt)

Open the **Radioconda Prompt** (`cmd.exe`) and run:

```cmd
git clone -b setup/clean-oot-structure [https://github.com/camj92hp/Numerical_anlysis.git](https://github.com/camj92hp/Numerical_anlysis.git)
cd Numerical_anlysis\gr-rf_music

mkdir build
cd build
cmake -G Ninja -DCMAKE_INSTALL_PREFIX="%CONDA_PREFIX%" ..
cmake --build . --target install

python -c "from gnuradio import rf_music; print(rf_music.rf_peak_detector)"

```

*(If `Ninja` is not installed in your environment, run `cmake -DCMAKE_INSTALL_PREFIX="%CONDA_PREFIX%" ..` followed by `cmake --build . --config Release --target install`.)*

---

### 3. Raspberry Pi 4 (Raspberry Pi OS / Debian)

1. **Install build dependencies (first time only):**
```bash
sudo apt update && sudo apt install -y cmake build-essential gnuradio-dev python3-dev

```


2. **Build and install into Debian's `dist-packages` path:**
```bash
git clone -b setup/clean-oot-structure [https://github.com/camj92hp/Numerical_anlysis.git](https://github.com/camj92hp/Numerical_anlysis.git)
cd Numerical_anlysis/gr-rf_music

mkdir -p build && cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DGR_PYTHON_DIR=/usr/lib/python3/dist-packages ..
make -j4
sudo make install
sudo ldconfig

python3 -c "from gnuradio import rf_music; print(rf_music.rf_peak_detector)"

```



---

## Running the Flowgraph

1. Launch GNU Radio Companion from the repository root:
```bash
gnuradio-companion flowgraphs/final-project.grc

```


2. Click the **Reload Blocks** button on the top toolbar (`Ctrl+R`) if any custom block initially appears red.
3. Click **Execute the flowgraph** (`F6`) to run the spectrum analyzer and synthesizer.

---

## Adding or Updating Custom Blocks (`note_synthesizer`)

To add the second custom block inside `gr-rf_music`:

```bash
cd Numerical_anlysis/gr-rf_music
gr_modtool add -t sync -l python note_synthesizer

```

After adding a new block or editing any `.block.yml` file, re-run the `cmake` and `install` commands for your OS above. For pure Python edits inside existing `.py` files, run `make install` (or `cmake --build . --target install` on Windows) from inside `gr-rf_music/build` and press **Reload Blocks** (`Ctrl+R`) in GNU Radio Companion.

```

```
