# aidevgen engine: builds for more devices

This repository holds one build recipe, two small files that go into every package it makes, and the
launcher's code for Mac and Android (a patch on top of the release source).
The recipe takes the aidevgen engine source at a release tag and compiles it on GitHub's machines
for devices that the two tested release packages (Windows x64 and Linux x64) do not cover.

- The engine, its guide and the tested releases: https://github.com/aiddevgen-dev/aidevgen-engine
- The recipe: [`.github/workflows/aidevgen-builds.yml`](.github/workflows/aidevgen-builds.yml)

## Read this first: everything made here is UNTESTED

Every file this recipe makes has `UNTESTED` in its name. Three marks say how far a build got:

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

## Limits of version 1.2.6 in these builds

- Version 1.2.6 has launcher code for Windows and Linux only. For Mac and Android the missing code is in
  [`patches/`](patches/) and is added when the package is made. It is new, and on a Mac the launcher
  plans for the processor only.
- The launcher (`aidevgen`) of version 1.2.6 picks NVIDIA (CUDA) and Vulkan cards. With an AMD ROCm,
  Intel SYCL or OpenVINO library the card is used by starting `llama-server` yourself; each of those
  packages has a text file that says how. The same holds for Metal and OpenCL: start `llama-server`
  yourself and add `-ngl 99`.
- On ARM processors, one routine for the ternary model type runs in its plain form, not the form
  tuned for the processor. Replies are the same.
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
