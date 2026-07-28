# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path


ROOT = Path(SPECPATH)
questions = ROOT / "questions.json"
fixation_questions = ROOT / "fixation_questions.json"
memory_cards = ROOT / "service_memory_cards.json"
service_list = ROOT / "service_list.json"
icon = ROOT / "assets" / "icon.ico"

a = Analysis(
    ["main.py"],
    pathex=[str(ROOT)],
    binaries=[],
    datas=[
        (str(questions), "."),
        (str(fixation_questions), "."),
        (str(memory_cards), "."),
        (str(service_list), "."),
        (str(icon), "assets"),
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="AWS-AIF-Quiz-V2",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(icon),
)
