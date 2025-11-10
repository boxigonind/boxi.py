from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Dict, Optional, Any
import pygame
_game_ref = None
_tools: Dict[str, Dict[str, Any]] = {}

def set_game(game) -> None:
    global _game_ref
    _game_ref = game

def get_game():
    return _game_ref

def get_tools() -> Dict[str, Dict[str, Any]]:
    return _tools

def _ensure_unique_key(key: str) -> str:
    base = key
    i = 1
    existing = set([t.get('key') for t in getattr(_game_ref, 'ui_tiles', [])]) | set(_tools.keys())
    k = key
    while k in existing:
        i += 1
        k = f'{base}{i}'
    return k

def _load_icon(icon: Any) -> Optional[pygame.Surface]:
    if icon is None:
        return None
    if isinstance(icon, pygame.Surface):
        return icon
    g = get_game()
    if g is not None and hasattr(g, '_load_image'):
        try:
            surf = g._load_image(str(icon))
            if surf is not None:
                return surf
        except Exception:
            pass
    try:
        return pygame.image.load(str(icon)).convert_alpha()
    except Exception:
        return None

def register_tool(*, key: str, label: str, color: tuple[int, int, int], icon: Optional[pygame.Surface], spawn_fn: Callable[[Any, int, int, int], None], kind: str) -> str:
    global _tools
    g = get_game()
    if g is None:
        raise RuntimeError('DgPy: game is not set; call set_game(game) before registering tools')
    key = _ensure_unique_key(key)
    tile = {'key': key, 'label': label.upper(), 'color': color, 'surf': icon}
    try:
        g.ui_tiles.append(tile)
        if hasattr(g, '_layout_overlay_ui'):
            g._layout_overlay_ui()
    except Exception:
        pass
    _tools[key] = {'key': key, 'label': label, 'color': color, 'icon': icon, 'spawn': spawn_fn, 'type': kind}
    return key
