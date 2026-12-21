#!/usr/bin/env python3
"""Background-only real-render process and OS window audit helpers.

The renderer is launched with STARTUPINFO SW_HIDE and an offscreen window
position.  Actual GPU frames are rendered through Godot's Windows display
driver (ANGLE/OpenGL3) while the harness verifies that the game window is not
foreground and is not visible on the virtual desktop.
"""

from __future__ import annotations

import ctypes
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class ProcessBundle:
    proc: subprocess.Popen[bytes]
    stdout_path: Path
    stderr_path: Path
    stdout_handle: Any
    stderr_handle: Any

    def close_handles(self) -> None:
        try:
            self.stdout_handle.close()
        finally:
            self.stderr_handle.close()


def hidden_popen(args: list[str], *, cwd: Path, env: dict[str, str], stdout_path: Path, stderr_path: Path) -> ProcessBundle:
    stdout_path.parent.mkdir(parents=True, exist_ok=True)
    stderr_path.parent.mkdir(parents=True, exist_ok=True)
    out = stdout_path.open("wb")
    err = stderr_path.open("wb")
    kwargs: dict[str, Any] = {
        "cwd": str(cwd), "env": env, "stdout": out, "stderr": err,
    }
    if os.name == "nt":
        si = subprocess.STARTUPINFO()
        si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        si.wShowWindow = 0  # SW_HIDE
        kwargs["startupinfo"] = si
        kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
    proc = subprocess.Popen(args, **kwargs)
    return ProcessBundle(proc, stdout_path, stderr_path, out, err)


def _win32():
    if os.name != "nt":
        return None
    from ctypes import wintypes
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
    user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    user32.IsWindowVisible.argtypes = [wintypes.HWND]
    user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
    user32.GetForegroundWindow.restype = wintypes.HWND
    user32.EnumWindows.argtypes = [ctypes.c_void_p, wintypes.LPARAM]
    user32.GetSystemMetrics.argtypes = [ctypes.c_int]
    user32.GetSystemMetrics.restype = ctypes.c_int
    return user32, wintypes, ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)


def window_audit(pid: int, *, title_hint: str = "Windforge") -> dict[str, Any]:
    """Return objective OS-level window state for the renderer process."""
    api = _win32()
    if api is None:
        return {"available": False, "reason": "non-Windows host"}
    user32, wintypes, enum_proc = api
    windows: list[dict[str, Any]] = []

    def callback(hwnd, _lparam):
        win_pid = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(win_pid))
        length = user32.GetWindowTextLengthW(hwnd)
        title_buf = ctypes.create_unicode_buffer(max(1, length + 1))
        user32.GetWindowTextW(hwnd, title_buf, len(title_buf))
        class_buf = ctypes.create_unicode_buffer(256)
        user32.GetClassNameW(hwnd, class_buf, 256)
        title = title_buf.value
        if int(win_pid.value) == int(pid) or title_hint.lower() in title.lower():
            rect = wintypes.RECT()
            user32.GetWindowRect(hwnd, ctypes.byref(rect))
            is_foreground = bool(user32.GetForegroundWindow() == hwnd)
            windows.append({
                "hwnd": int(hwnd) if hwnd else 0,
                "pid": int(win_pid.value),
                "title": title,
                "class": class_buf.value,
                "is_visible": bool(user32.IsWindowVisible(hwnd)),
                "is_foreground": is_foreground,
                "rect": {"left": int(rect.left), "top": int(rect.top), "right": int(rect.right), "bottom": int(rect.bottom)},
            })
        return True

    user32.EnumWindows(enum_proc(callback), 0)
    vx = int(user32.GetSystemMetrics(76))
    vy = int(user32.GetSystemMetrics(77))
    vw = int(user32.GetSystemMetrics(78))
    vh = int(user32.GetSystemMetrics(79))
    virtual = {"left": vx, "top": vy, "right": vx + vw, "bottom": vy + vh}

    def intersects(rect: dict[str, int]) -> bool:
        return not (
            rect["right"] <= virtual["left"] or rect["left"] >= virtual["right"]
            or rect["bottom"] <= virtual["top"] or rect["top"] >= virtual["bottom"]
        )

    for w in windows:
        w["intersects_virtual_screen"] = intersects(w["rect"])
    visible_on_screen = any(w["is_visible"] and w["intersects_virtual_screen"] for w in windows)
    # A hidden window may retain the OS foreground handle even though it is not
    # visible on screen.  The background-only invariant is about a *visible*
    # foreground window or any on-screen visibility; record both facts
    # separately so the audit stays fail-closed on actual visible intrusion.
    foreground_is_game = any(w["is_foreground"] and w["is_visible"] for w in windows)
    return {
        "available": True,
        "pid": pid,
        "virtual_screen": virtual,
        "windows": windows,
        "foreground_is_game": foreground_is_game,
        "foreground_handle_is_game_including_hidden": any(w["is_foreground"] for w in windows),
        "visible_on_screen": visible_on_screen,
        "background_only_observed": (not foreground_is_game) and (not visible_on_screen),
    }


def hide_window(handle: int) -> bool:
    api = _win32()
    if api is None or not handle:
        return False
    user32, _wintypes, _enum_proc = api
    return bool(user32.ShowWindow(handle, 0))  # SW_HIDE


def merge_audits(samples: list[dict[str, Any]]) -> dict[str, Any]:
    if not samples:
        return {"available": False, "samples": 0, "background_only_observed": False}
    return {
        "available": any(s.get("available") for s in samples),
        "samples": len(samples),
        "foreground_is_game_any": any(bool(s.get("foreground_is_game")) for s in samples),
        "visible_on_screen_any": any(bool(s.get("visible_on_screen")) for s in samples),
        "background_only_observed": all(bool(s.get("background_only_observed")) for s in samples),
        "window_sets": samples,
    }
