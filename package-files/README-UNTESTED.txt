aidevgen engine: UNTESTED build
===============================

This package was compiled on a GitHub machine from the aidevgen engine source.
It has NOT been run on the device it is made for.

What was checked
  - The source compiled without errors for this device family.
  - Where the build machine could run the programs, they were started once with a tiny
    model on the processor.
  - No build machine has a graphics card. Card libraries were compiled, never run.

What was not checked
  - A real model, a real graphics card, speed, long chats.

The tested packages (Windows x64 and Linux x64) are on the release page:
  https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest

How to start
  Every package holds the engine (llama-server) and the launcher (aidevgen, aidevgen.exe on Windows):
      aidevgen                 picks a setup for this PC and shows it
      aidevgen --dothemath     shows every setup for this PC
      aidevgen --help          lists every option
  The launcher chooses NVIDIA (CUDA) and Vulkan cards, and the processor. Other card libraries
  (AMD ROCm, Intel SYCL, OpenVINO, OpenCL, Metal on a Mac) are used by starting llama-server
  yourself, as described in docs/usage.md of the source and in the text file of the package:
      https://github.com/aiddevgen-dev/aidevgen-engine
  On Mac and Android the launcher's code is new in these builds and has not run on a real device.

What it needs on your PC
  - Linux: the OpenMP run-time library (libgomp1 on Debian and Ubuntu), and a system at
    least as new as the one the package was built on.
  - A card library needs the card maker's run-time files of the matching version.
    A text file in the package names them where that applies.

If you try it, please tell us what happened: that it works, or the message it prints,
with the name of your device. Every report moves a build from "untested" to "tested".
  https://github.com/aiddevgen-dev/aidevgen-engine/issues

Files
  draft_vocab_65536.txt   word list the engine uses for guessing ahead on the processor;
                          keep it next to the programs
  LICENSE, NOTICE, licenses/   licence texts
