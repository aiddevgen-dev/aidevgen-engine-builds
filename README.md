# aidevgen engine: builds for more devices

This repository holds one build recipe and two small files that go into every package it makes. While
a version is being tried before its release, its source changes are here too, as one patch on top of
the last release tag ([`patches/`](patches/)).
The recipe takes the aidevgen engine source at a release tag and compiles it on GitHub's machines
for devices that the two tested release packages (Windows x64 and Linux x64) do not cover.

- The engine, its guide and the tested releases: https://github.com/aiddevgen-dev/aidevgen-engine
- The recipe: [`.github/workflows/aidevgen-builds.yml`](.github/workflows/aidevgen-builds.yml)

## Read this first: these are preview builds

Every file this recipe makes has `PREVIEW` in its name. A preview build was compiled on GitHub's machines
and has not yet been run on a real device of its kind: we do not own these devices. If you do, please try
the package for it and tell us what happened: https://github.com/aiddevgen-dev/aidevgen-engine/issues

Until 2026-12-30 the word in the names was `UNTESTED`. The v1.2.7 packages on the engine's release page
were made by the recipe as it was then and renamed afterwards: their content is unchanged, and the text
file inside each is still called `README-UNTESTED.txt`. From the next build on it is `README-PREVIEW.txt`.

Three marks say how far a build got:

| Mark | Meaning |
|---|---|
| Built | The source compiled without errors on a GitHub machine. |
| Self-check | The programs were started once on a GitHub machine, with a tiny model, on the processor. |
| Tested | Somebody ran it on the real device with a real model and told us. |

No GitHub machine has a graphics card. Card libraries are compiled and listed, never run.
A build reaches "Tested" only through a report from a person who has the device.

## The builds

| Name | For | In the package |
|---|---|---|
| `linux-arm64` | Linux on ARM processors | engine and launcher |
| `windows-arm64` | Windows on ARM processors (Snapdragon X class) | engine and launcher |
| `macos-arm64` | Mac with an Apple processor (M1 and later), with Metal | engine and launcher |
| `macos-x64` | Mac with an Intel processor, processor only | engine and launcher |
| `linux-x64-rocm` | Linux x64 with an AMD card through ROCm | engine, launcher, AMD card library |
| `windows-x64-rocm` | Windows x64 with an AMD card through ROCm | engine, launcher, AMD card library |
| `linux-arm64-cuda` | Linux on ARM with an NVIDIA card | engine, launcher, NVIDIA card library |
| `linux-arm64-vulkan` | Linux on ARM with Vulkan graphics | engine, launcher, Vulkan library |
| `windows-arm64-vulkan` | Windows on ARM with Vulkan graphics | engine, launcher, Vulkan library |
| `linux-x64-sycl` | Linux x64 with an Intel card through SYCL | engine, launcher, Intel card library |
| `windows-x64-sycl` | Windows x64 with an Intel card through SYCL | engine, launcher, Intel card library |
| `linux-x64-openvino` | Linux x64 with OpenVINO | engine, launcher, OpenVINO library |
| `windows-x64-openvino` | Windows x64 with OpenVINO | engine, launcher, OpenVINO library |
| `android-arm64` | Android on ARM processors | engine and launcher |
| `android-arm64-opencl` | Android with Adreno graphics through OpenCL | engine and launcher |
| `linux-arm64-opencl` | Linux on ARM with Adreno graphics through OpenCL | engine, launcher, OpenCL library |
| `windows-arm64-opencl` | Windows on ARM with Adreno graphics through OpenCL | engine, launcher, OpenCL library |
| `linux-s390x` | Linux on IBM Z | engine and launcher |
| `linux-ppc64le` | Linux on POWER | engine and launcher |
| `linux-riscv64` | Linux on RISC-V | engine and launcher |
| `linux-loongarch64` | Linux on LoongArch | engine and launcher |
| `ios-xcframework` | iPhone and iPad: a framework for app makers | library only (an app there cannot start separate programs) |

Every package holds the engine and the launcher together; the iPhone library is the one exception.
In the three Windows x64 rows the engine and the launcher are the released Windows x64 package of the
same version, taken as it is without its NVIDIA files, with the card library added.

## Version 1.2.7 in these builds

Version 1.2.7 is released, and this branch builds its tag `v1.2.7` as it is. Before the release the
same source was built as the tag `v1.2.6` plus [`patches/v1.2.7.patch`](patches/v1.2.7.patch); that
file is kept for the record and is not applied any more.

- The launcher's code for Mac and Android is part of the source from version 1.2.7 on. It is new and
  has not run on a real device.
- By itself the launcher (`aidevgen`) picks NVIDIA (CUDA) cards, Vulkan cards with their own memory,
  and the processor, as before. New: a card used through AMD ROCm, Intel SYCL, OpenVINO, OpenCL or
  Metal, and built-in graphics that share the memory with the processor, are listed as an "untested
  card type" and used when asked for: `aidevgen --library NAME` (`rocm`, `sycl`, `openvino`,
  `opencl`, `metal`, `vulkan`), or `aidevgen --where gpu` on a PC with no other usable card. None of
  this has been tried on a real device. If the start on such a card fails, the launcher goes on with
  the processor. `llama-server` can also be started by hand; each package has a text file that says how.
- The three Windows x64 card-library builds put the library around the released Windows x64 package
  of the same version, so they can only be finished once that version is released.
- The Linux packages are made on Ubuntu 24.04 and need a system of that age or newer.
- `linux-s390x`, `linux-riscv64` and `linux-loongarch64` have no HTTPS, so they cannot download a model.
  Put the model file on the machine yourself and start `llama-server -m <model file>`.

## Start a run

Actions, then "aidevgen builds", then "Run workflow". In `builds` write `all`, or the names you want
separated by spaces. The files stay on the run's page for 7 days. Nothing is attached to a release.

## Tried one? Please tell us

Open an issue with the name of the package, the device, and what happened (it works, or the message
it prints): https://github.com/aiddevgen-dev/aidevgen-engine/issues

## License

**AIDevGen License.** The files in this repository and every package the recipe makes come under the
same license as the aidevgen engine. Its text is in the engine repository
([`LICENSE`](https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/LICENSE)) and inside every
package (`LICENSE`, `NOTICE`, `licenses/`).

- **Free use.** Personal use, research and evaluation are free, and so is commercial use by an
  organization whose annual revenue is USD 100,000 or less. One condition: display
  "Powered by AIDevGen" in products or distributions that use it.
- **Commercial license required.** An organization whose annual revenue is above USD 100,000 needs a
  commercial license from AIDevGen before it uses these builds commercially. Registering or sending
  a message is not a license. Request a commercial license at
  [aidevgen.org/getintouch](https://aidevgen.org/getintouch/) or hello@aidevgen.org.
