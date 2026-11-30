# Installing the software for the labs of Radio Propagation

You need Python, installed with **Miniconda**, and either **VS Code** or **Jupyter Notebook**, on
Windows or Ubuntu, with about 3 GB of free disk space. You do not install Sionna RT, the ray tracer:
the notebooks of the labs install it by themselves. Do this once, before the first lab.

## 1. Python, with Miniconda

**Windows:** download and run
[Miniconda3-latest-Windows-x86_64.exe](https://repo.anaconda.com/miniconda/Miniconda3-latest-Windows-x86_64.exe)
with the default options, or install it from PowerShell:

```
curl.exe -o miniconda.exe https://repo.anaconda.com/miniconda/Miniconda3-latest-Windows-x86_64.exe
Start-Process -Wait .\miniconda.exe "/S /D=$env:USERPROFILE\miniconda3"
Remove-Item miniconda.exe
```

(If your Windows user name contains spaces or accents, install Miniconda in `C:\miniconda3`: choose
that folder in the installer, or use `/D=C:\miniconda3` in PowerShell.) Then open
**Anaconda Prompt (miniconda3)** from the Start menu.

**Ubuntu:** run the two commands below in a terminal. Accept the license, answer `yes` when the
installer asks to initialize conda, then close and reopen the terminal.

```
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
bash Miniconda3-latest-Linux-x86_64.sh
```

Then, in the Anaconda Prompt (Windows) or in the terminal (Ubuntu), create the environment of the
course:

```
conda create -n sionna-rt-course -c conda-forge --override-channels python=3.12 -y
conda activate sionna-rt-course
```

## 2. Option A: VS Code

1. Install [VS Code](https://code.visualstudio.com/download) (Ubuntu: `sudo snap install code --classic`).
2. In VS Code, open *Extensions* (Ctrl+Shift+X) and install **Python** and **Jupyter**, both by
   Microsoft.
3. In the Anaconda Prompt (Windows) or in the terminal (Ubuntu), install the Jupyter kernel:

```
conda activate sionna-rt-course
pip install ipykernel
```

4. In VS Code, *File → Open Folder*: open the folder of the lab, then the notebook. Click
   **Select Kernel** (top right) → *Python Environments* → **sionna-rt-course**.

## 3. Option B: Jupyter Notebook, from the terminal

In the Anaconda Prompt (Windows) or in the terminal (Ubuntu), install Jupyter Notebook and start it
in the folder of the lab (for example `cd Downloads\setup` on Windows, `cd ~/Downloads/setup` on
Ubuntu):

```
conda activate sionna-rt-course
pip install notebook
cd <folder of the lab>
jupyter notebook
```

Jupyter Notebook opens in the browser: click the notebook to open it. Next time, only the
`conda activate`, `cd` and `jupyter notebook` lines are needed.

## 4. Test, before the first lab

Open `testing_lab_radio_propagation.ipynb`, in this folder, and run its two cells (Shift+Enter). The
first cell installs Sionna RT: the first time it takes a few minutes and downloads about 200 MB. The
second cell shows the city of Munich: if you see it, you are ready for the labs.

## 5. GPU or CPU

Sionna RT runs on an NVIDIA GPU if there is one, otherwise on the CPU, where it needs the LLVM library.
If the first cell says that LLVM is missing:

- **Windows:** download
  [LLVM-20.1.8-win64.exe](https://github.com/llvm/llvm-project/releases/download/llvmorg-20.1.8/LLVM-20.1.8-win64.exe)
  and run it (it asks for administrator rights). Choose *Add LLVM to the system PATH for all users*
  and keep the folder `C:\Program Files\LLVM`, where the first cell finds LLVM by itself. Or, in
  PowerShell: `winget install --id LLVM.LLVM --version 20.1.8 -e`.
- **Ubuntu:** `sudo apt install llvm`.

Then restart the kernel and run the first cell again.

With an NVIDIA GPU, if a cell stops with a CUDA error (an old driver, or a GPU with little memory),
set `FORCE_CPU = True` at the top of the first cell, restart the kernel and run the cells again:
Sionna RT then runs on the CPU, with LLVM as above.
