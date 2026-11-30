# Sionna RT for Radio Propagation

Open teaching material on ray tracing for radio propagation with
[Sionna RT](https://nvlabs.github.io/sionna/rt/), developed for the MSc course *Radio
Propagation*. It explains what a ray tracer for radio propagation is, validates it against the
theory students know (Friis, the two-ray model with Fresnel coefficients), and uses it to study
multipath, delay spread, coherence bandwidth and coverage. In Lab 2, students explore these topics
by changing the parameters of ready-made experiments (frequency, antennas, materials, positions,
number of interactions and of rays) and explaining what they observe: no programming is required.
In Lab 3, groups characterize two real cities, Paris and Munich, as seen by the same small cell:
they complete the key code cells with the help of a reference notebook, compare the cities with the
3GPP model of the lectures, plan where to place the small cells, and present their analysis.

## Contents

Each folder of `notebooks/` is self-contained: `setup` holds the installation instructions
([`installation.md`](notebooks/setup/installation.md), also as PDF) and a notebook that tests the
installation, to use before the first lab; `lab2-session` and `lab3-session` hold the notebooks of
the two lab sessions with the helper files they import; `others` holds the lecture demo and the longer
versions of the two labs.

| Notebook | Description | Open |
|---|---|---|
| [`notebooks/lab2-session/02_lab_1h_student.ipynb`](notebooks/lab2-session/02_lab_1h_student.ipynb) | Lab 2: free space, the two-ray model, a street canyon and the distortion of a pulse (1 hour, alone or in pairs, after the lecture) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/giulia-open-lab/sionna-rt-course/blob/main/notebooks/lab2-session/02_lab_1h_student.ipynb) |
| [`notebooks/lab3-session/03_lab_cities_2h_student.ipynb`](notebooks/lab3-session/03_lab_cities_2h_student.ipynb) | Lab 3: characterizing two cities, Paris and Munich (2 hours, in groups of two; presentation in the next session) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/giulia-open-lab/sionna-rt-course/blob/main/notebooks/lab3-session/03_lab_cities_2h_student.ipynb) |
| [`notebooks/lab3-session/03_reference.ipynb`](notebooks/lab3-session/03_reference.ipynb) | Reference for Lab 3: examples of the Python, NumPy and Sionna RT syntax the lab needs, from simple to advanced (saved with outputs) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/giulia-open-lab/sionna-rt-course/blob/main/notebooks/lab3-session/03_reference.ipynb) |
| [`notebooks/others/01_instructor_demo.ipynb`](notebooks/others/01_instructor_demo.ipynb) | Lecture demo (about 60 min, run live by the instructor; saved with outputs) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/giulia-open-lab/sionna-rt-course/blob/main/notebooks/others/01_instructor_demo.ipynb) |
| [`notebooks/others/02_lab_student.ipynb`](notebooks/others/02_lab_student.ipynb) | Lab 2, 2-hour version: also radio maps, frequency and materials | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/giulia-open-lab/sionna-rt-course/blob/main/notebooks/others/02_lab_student.ipynb) |
| [`notebooks/others/03_lab_cities_student.ipynb`](notebooks/others/03_lab_cities_student.ipynb) | Lab 3, longer version: a fuller robustness exercise | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/giulia-open-lab/sionna-rt-course/blob/main/notebooks/others/03_lab_cities_student.ipynb) |

The notebooks use `sionna-rt` 2.2.0 (with Mitsuba 3.9.1 and Dr.Jit 1.5.0). They run on a GPU or,
more slowly, on a CPU. They use only the scenes that ship with Sionna RT or that are built in the
code, so no extra download is needed.

## Running on Google Colab

1. Click the **Open in Colab** badge of the notebook.
2. Optional: *Runtime → Change runtime type → T4 GPU*. Without a GPU the notebooks run on the CPU.
3. Run the first code cell (setup). On a fresh runtime it installs `sionna-rt==2.2.0` (about
   280 MB) and **restarts the runtime**, as the official Sionna tutorials do. This is expected:
   when Colab says the session has restarted, **run the setup cell again**.
4. The setup cell prints the versions and the Mitsuba variant: `cuda_ad_mono_polarized` (GPU) or
   `llvm_ad_mono_polarized` (CPU). In the labs it also downloads the helper files
   (`lab_helpers.py`, `lab3_helpers.py`) from this repository. Then run the cells in order.

To keep your work on Colab, save a copy in your Drive (*File → Save a copy in Drive*) or download
the `.ipynb` file (*File → Download → Download .ipynb*).

## Running on your own computer or on the lab computers

You need Python 3.11, 3.12 or 3.13 (the pinned NumPy and matplotlib versions have no wheels for
Python 3.14) and, on a computer without an NVIDIA GPU, the LLVM library (see below).

```bash
git clone https://github.com/giulia-open-lab/sionna-rt-course.git
cd sionna-rt-course
python3 -m venv ~/venvs/sionna-rt-course              # or a conda environment
source ~/venvs/sionna-rt-course/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name sionna-rt-course --display-name "Python (sionna-rt-course)"
```

On Windows, in the *Anaconda Prompt* (or with `py -3.12 -m venv` instead of conda):

```bat
git clone https://github.com/giulia-open-lab/sionna-rt-course.git
cd sionna-rt-course
conda create -n sionna-rt-course python=3.12 -y
conda activate sionna-rt-course
pip install -r requirements.txt
python -m ipykernel install --user --name sionna-rt-course --display-name "Python (sionna-rt-course)"
```

Then open the notebook in Jupyter (or VS Code) and select the kernel **Python
(sionna-rt-course)**. If Jupyter is not installed on the computer, also run
`pip install jupyterlab` in the environment and start it with `jupyter lab`. The lab notebooks
import the helper files of their folder (`lab_helpers.py`, and `lab3_helpers.py` for Lab 3): keep
them in the same folder as the notebook. If the selected kernel has no sionna-rt, the setup cell installs
it by itself with pip in the environment of the kernel (a few minutes, only the first time).

### Note for the lab administrators: LLVM for the CPU

Without an NVIDIA GPU, Sionna RT runs on the CPU through Dr.Jit's LLVM backend, which needs the
LLVM shared library (`libLLVM`). It cannot be installed with pip:

- **Ubuntu/Debian:** `sudo apt install libllvm18` (or another `libllvmNN` package available in the
  distribution). Dr.Jit finds `/usr/lib/x86_64-linux-gnu/libLLVM*.so.*` automatically. The
  material was tested with LLVM 20.1, the version installed on Colab.
- **Windows:** install LLVM with the official installer (`LLVM-<version>-win64.exe`, from
  https://github.com/llvm/llvm-project/releases): the setup cell finds
  `C:\Program Files\LLVM\bin\LLVM-C.dll` by itself.
- **Elsewhere:** set the environment variable `DRJIT_LIBLLVM_PATH` to the full path of the LLVM
  shared library.

If the library is missing, the setup cell stops with the message *"No GPU was found and the LLVM
library needed by the CPU variant is missing"*.

## Execution times

Measured with a clean kernel and an empty Dr.Jit kernel cache (the first call of each solver
includes the compilation of its kernels):

| Notebook | GPU (NVIDIA RTX A6000) | CPU, 2 threads (as on Colab without GPU) |
|---|---|---|
| Lecture demo, whole notebook | about 1 min | about 5 min (slowest cell about 50 s) |
| Lab 2, every experiment once with its default values | about 15 s | about 35 s (slowest cell about 10 s) |
| Lab 3, every exercise completed (as in the solutions) | about 20 s | about 5 min (Exercise 5 about 2 min, Exercise 6 about 1.5 min with one small cell) |
| Lab 3 reference notebook | a few seconds | about 10 s |

Lab 3 needs about 5 GB of memory (RAM) on the CPU, mostly for the paths of the 400 receivers of
Exercises 4 and 6. In Lab 2, each further run of an experiment takes from about one second to about 10 s on the CPU. These measurements were made on a workstation. Colab itself (T4 GPU or 2 vCPUs) was not measured
and is slower than this workstation, so expect longer times there (see the manual Colab checklist
below).

## Troubleshooting

- **"pip could not install sionna-rt in this kernel"** (outside Colab): the setup cell installs
  sionna-rt by itself in the Python of the kernel, and pip failed (its message is shown), e.g. on a
  system Python that does not allow it. Select the kernel **Python (sionna-rt-course)**, or activate
  the environment and run `pip install -r requirements.txt`.
- **"sionna-rt is now installed: restart the kernel"**: NumPy or matplotlib had been imported before
  the installation. Restart the kernel and run the setup cell again.
- **The Colab session restarts after the setup cell:** expected on the first run; run the setup
  cell again.
- **No GPU:** nothing to do; the CPU variant is selected automatically. To force the CPU on a
  machine with a GPU, set `FORCE_CPU = True` in the setup cell and restart the kernel.
- **LLVM error on a CPU-only machine:** see *Note for the lab administrators* above.
- **Numbers slightly different from a classmate's or from the saved outputs:** ray tracing with
  a finite number of rays is not bit-for-bit reproducible. The GPU and CPU variants can also find
  slightly different sets of weak diffracted paths (up to a few tenths of a dB in some cases).
  These small differences do not change the trends that the lab asks you to explain.
- **A lab experiment stops with an error such as `Invalid ITU material type`:** a parameter has a
  value that is not allowed; the comment next to each parameter lists the possible values.
- **`No module named 'lab_helpers'` (or `'lab3_helpers'`):** open the lab from the `notebooks`
  folder of the cloned repository, where the helper files are; on Colab, run the setup cell first
  (it downloads them).
- **Lab 3 stops with `NotImplementedError: Ex N.M not completed yet`:** expected until you complete
  that TODO cell; the examples it cites ("ref helpers 1.4": example 1.4 of `03_reference.ipynb`)
  show the syntax to use.
- **The log of a lab exercise starts again from run 1:** restarting the kernel clears the logs.
  The logs already printed under the experiment cells stay in the notebook until you run those
  cells again, so do not restart the kernel before saving.

## Manual Colab checklist (for instructors)

These steps could not be run automatically and should be done once on Colab before the lecture:

1. Open the notebooks with the badges, once with a **T4 GPU** runtime and once with a **CPU**
   runtime.
2. Run the setup cell: it should install `sionna-rt==2.2.0`, restart the runtime, and after a
   second run print the variant (`cuda_ad_mono_polarized` on T4, `llvm_ad_mono_polarized` on CPU)
   with no LLVM error.
3. Demo: *Runtime → Run all*. Expect no error, and note the slowest cells: they should take less
   than 60 s on the T4 and less than 3 min on the CPU.
4. Lab 2 (both student versions): *Runtime → Run all*. No cell should fail: every experiment runs once
   with its default values.
5. Lab 3: the reference notebook runs with no error; each student version runs Exercise 0 and stops
   at the first TODO cell with `NotImplementedError: Ex 1.1 not completed yet`.

## Repository structure

```
README.md, LICENSE, requirements.txt
notebooks/setup/installation.md, .pdf               installation instructions for students (Windows and Ubuntu)
notebooks/setup/testing_lab_radio_propagation.ipynb  installation test: the setup cell of the labs and Munich
notebooks/lab2-session/02_lab_1h_student.ipynb      Lab 2, student version (no outputs), generated by the script
notebooks/lab2-session/lab_helpers.py               helpers of Lab 2 (scenes, receivers, logs), also used by Lab 3
notebooks/lab3-session/03_lab_cities_2h_student.ipynb  Lab 3, student version (no outputs), generated by the script
notebooks/lab3-session/03_reference.ipynb           reference for Lab 3: Python, NumPy and Sionna RT examples, with outputs
notebooks/lab3-session/lab3_helpers.py              helpers of Lab 3 (cities, receivers, small cells, 3GPP UMi, plots, CIR, results)
notebooks/lab3-session/lab_helpers.py               copy of the helpers of Lab 2
notebooks/others/01_instructor_demo.ipynb           lecture demo, with outputs
notebooks/others/02_lab_student.ipynb               Lab 2, 2-hour version, generated by the script
notebooks/others/03_lab_cities_student.ipynb        Lab 3, longer version, generated by the script
notebooks/others/03_reference.ipynb, lab_helpers.py, lab3_helpers.py   copies, for the two longer versions
tools/make_student_version.py                       generates a student version from a solutions notebook
tools/sync_shared_files.py                          keeps the copies of the shared files identical
tools/make_pdf.py                                   makes installation.pdf from installation.md
```

The student notebooks are generated by `tools/make_student_version.py` from solutions notebooks
kept in the instructors' private repository: do not edit them by hand.

## References

- Sionna RT documentation: https://nvlabs.github.io/sionna/rt/index.html
- F. Aït Aoudia et al., "Sionna RT: Technical Report", arXiv:2504.21719, 2025.
- ITU-R P.2040-4 (09/2025), "Effects of building materials and structures on radiowave
  propagation in the range of 1 MHz to 450 GHz".
- 3GPP TR 38.901 V19.5.0, "Study on channel model for frequencies from 0.5 to 100 GHz".

## License

The course material is released under the [MIT License](LICENSE). Sionna RT, Mitsuba and Dr.Jit
are third-party software with their own licenses (Sionna RT: Apache-2.0).
