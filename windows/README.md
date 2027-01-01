# Spoils of War – VCMI 1.7.4 Windows x64 (parked)

This is the separate experimental Windows port, not a replacement for the Mac 1.7.3 build. No Windows workflow is triggered and nothing is installed on the Dell.

## When returning to the project

Use a personal or explicitly authorized Windows x64 machine. Prerequisites (not installed by the script): Git, Visual Studio Build Tools with desktop C++ and MSVC v142 (19.29) or compatible later compiler, Windows SDK, CMake, Ninja, Conan 2 available on PATH. Use an x64 Visual Studio Developer PowerShell.

Download all four files in this directory together. Run the preflight:

```powershell
.\build-windows-x64.ps1 -CheckOnly
```

Only once you deliberately want to build:

```powershell
.\build-windows-x64.ps1 -BuildRoot C:\vcmi-spoils-174 -Jobs 4
```

Use a new writable directory; choose another path if needed. The script downloads the official 1.7.4 sources and prebuilt dependencies, applies the patch, runs the standalone loot formula test, builds and creates a ZIP without installing VCMI or launching the game. Follow normal machine policies; do not override execution restrictions. Dependencies may require substantial disk space and download time. Build has not been exercised on Windows yet.

The patch retains the 1.7.3 mechanics, but uses an independent 1.7.4 save version (174001). Start a new save. A separately extracted app can still share VCMI user data, so back up saves and use an isolated test user/profile. Do not copy files over the existing installation. No original Heroes III assets are included.

References: https://github.com/vcmi/vcmi/blob/1.7.4/docs/developers/Conan.md and https://github.com/vcmi/vcmi/blob/1.7.4/.github/workflows/github.yml.

Status: git apply checked and tested against exact VCMI 1.7.4 files; standalone C++ math/transfer tests passed on Linux. Windows script, full compilation and gameplay not yet tested.
