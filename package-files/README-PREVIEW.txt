aidevgen engine: PREVIEW build
==============================

This package was compiled on a GitHub machine from the aidevgen engine source.
We do not own a device of this kind, so it has not yet been run on the device it is
made for. You may be the first: please try it and tell us what happened (see below).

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
  By itself the launcher picks NVIDIA (CUDA) cards, Vulkan cards with their own memory, and the
  processor. A card used through another library (AMD ROCm, Intel SYCL, OpenVINO, OpenCL, Metal on
  a Mac) and built-in graphics that share the memory are listed as an "untested card type": none of
  them has been tried on a real device. Such a card is used when you ask for it:
      aidevgen --library NAME      NAME: rocm, sycl, openvino, opencl, metal, vulkan
      aidevgen --where gpu         on a PC with no other usable card (not for OpenVINO)
      aidevgen --help library      says more
  If the start on such a card fails, the launcher goes on with the processor.
  llama-server can also be started by hand, as described in docs/usage.md of the source and in the
  text file of the package:
      https://github.com/aiddevgen-dev/aidevgen-engine
  On Mac and Android the launcher's code is new and has not run on a real device.

What it needs on your PC
  - Linux: the OpenMP run-time library (libgomp1 on Debian and Ubuntu), and a system at
    least as new as the one the package was built on.
  - A card library needs the card maker's run-time files of the matching version.
    A text file in the package names them where that applies.

Please tell us what happened: that it works, or the message it prints, with the name
of your device. Every report moves a build from "preview" to "tested".
  https://github.com/aiddevgen-dev/aidevgen-engine/issues

Files
  draft_vocab_65536.txt   word list the engine uses for guessing ahead on the processor;
                          keep it next to the programs
  LICENSE, NOTICE, licenses/   licence texts
