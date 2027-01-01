# Run in an x64 Visual Studio Developer PowerShell on an authorized PC.
# No installers, admin privileges, security changes or modifications to installed VCMI.
[CmdletBinding()]
param(
    [string]$BuildRoot = (Join-Path $env:USERPROFILE 'vcmi-spoils-build-174'),
    [switch]$CheckOnly,
    [ValidateRange(1,32)][int]$Jobs = 4
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
function Invoke-Native {
    param([string]$Exe, [string[]]$Arguments)
    & $Exe @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Exe failed (exit $LASTEXITCODE)" }
}
foreach ($cmd in @('git.exe','cl.exe','cmake.exe','ninja.exe','conan.exe','cpack.exe')) {
    if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) {
        throw "Missing $cmd. See README; nothing has been installed."
    }
}
if ($env:VSCMD_ARG_TGT_ARCH -ne 'x64') {
    throw 'Open an x64 Native Tools/Developer PowerShell for Visual Studio first.'
}
Invoke-Native 'cmake.exe' @('--version')
Invoke-Native 'conan.exe' @('--version')
Invoke-Native 'ninja.exe' @('--version')
if ($CheckOnly) { Write-Host 'Preflight passed. No source was downloaded.'; return }

$patch = Join-Path $PSScriptRoot 'spoils-of-war-1.7.4.patch'
$test = Join-Path $PSScriptRoot 'test_spoils.cpp'
if (!(Test-Path -LiteralPath $patch) -or !(Test-Path -LiteralPath $test)) {
    throw 'Patch or test missing. Download all files in windows-1.7.4.'
}
$BuildRoot = [IO.Path]::GetFullPath($BuildRoot)
if (Test-Path -LiteralPath $BuildRoot) { throw "Choose a new, empty build path: $BuildRoot already exists." }
New-Item -ItemType Directory -Path $BuildRoot | Out-Null
$src = Join-Path $BuildRoot 'source'
$archive = Join-Path $BuildRoot 'dependencies-windows-x64.txz'
$oldConan = $env:CONAN_HOME
$oldPackage = $env:VCMI_PACKAGE_FILE_NAME
$env:CONAN_HOME = Join-Path $BuildRoot 'conan-cache'
$env:VCMI_PACKAGE_FILE_NAME = 'VCMI-1.7.4-Spoils-of-War-Windows-x64'
Push-Location $BuildRoot
try {
    Invoke-Native 'git.exe' @('clone','--branch','1.7.4','--depth','1','https://github.com/vcmi/vcmi.git',$src)
    Set-Location $src
    Invoke-Native 'git.exe' @('submodule','update','--init','--recursive','--depth','1','AI/FuzzyLite','dependencies','launcher/lib/innoextract','test/googletest')
    Invoke-Native 'git.exe' @('apply','--check',$patch)
    Invoke-Native 'git.exe' @('apply',$patch)

    $testExe = Join-Path $BuildRoot 'test_spoils.exe'
    $testObj = Join-Path $BuildRoot 'test_spoils.obj'
    Invoke-Native 'cl.exe' @('/nologo','/std:c++17','/EHsc','/Iserver/battles',"/Fo$testObj","/Fe$testExe",$test)
    Invoke-Native $testExe @()

    Invoke-WebRequest -UseBasicParsing -Uri 'https://github.com/vcmi/vcmi-dependencies/releases/download/2026-03-11/dependencies-windows-x64.txz' -OutFile $archive
    Invoke-Native 'conan.exe' @('cache','restore',$archive)
    Invoke-Native 'conan.exe' @('profile','detect')
    Invoke-Native 'conan.exe' @('install','.','--output-folder=conan-generated','--build=never','--profile=dependencies/conan_profiles/msvc-x64','-s','&:build_type=RelWithDebInfo','-c','tools.env.virtualenv:powershell=powershell.exe','-o','&:target_pre_windows10=True')
    & (Join-Path $src 'conan-generated/conanrun.ps1')

    $preset = 'windows-msvc-ninja-release'
    Invoke-Native 'cmake.exe' @('--preset',$preset,'-DENABLE_DISCORD=OFF','-DCMAKE_C_COMPILER_LAUNCHER=','-DCMAKE_CXX_COMPILER_LAUNCHER=')
    Invoke-Native 'cmake.exe' @('--build','--preset',$preset,'--parallel',"$Jobs")
    Set-Location (Join-Path $src "out/build/$preset")
    Invoke-Native 'cpack.exe' @('-C','RelWithDebInfo','-G','ZIP','-D',"CPACK_PACKAGE_FILE_NAME=$env:VCMI_PACKAGE_FILE_NAME")
    $zip = Join-Path (Get-Location).Path "$env:VCMI_PACKAGE_FILE_NAME.zip"
    if (!(Test-Path -LiteralPath $zip)) { throw "Expected package was not found: $zip" }
    Write-Host "Build complete: $zip"
} finally {
    Pop-Location
    $env:CONAN_HOME = $oldConan
    $env:VCMI_PACKAGE_FILE_NAME = $oldPackage
}
