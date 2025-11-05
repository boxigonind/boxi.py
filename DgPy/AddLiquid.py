from __future__ import annotations

from typing import Optional, Any

import pygame

from .core import register_tool, _load_icon


def _sanitize_key(name: str) -> str:
	k = ''.join(ch.lower() if ch.isalnum() else '_' for ch in (name or 'liquid'))
	while '__' in k:
		k = k.replace('__', '_')
	return k.strip('_') or 'liquid'


def AddLiquid(
	name: str,
	*,
	key: Optional[str] = None,
	icon: Optional[Any] = None,
	color: tuple[int, int, int] = (100, 149, 237),
	attributes: Optional[dict] = None,
) -> str:
	"""Register a spawnable liquid based on Water behavior.

	Parameters:
	- name: Display name for spawn menu
	- key: Optional unique ID; derived from name if omitted
	- icon: Surface or path; optional
	- color: Tile color when no icon
	- attributes: Reserved (viscosity, etc.)

	Returns: the actual unique key used for the tool
	"""
	k = key or _sanitize_key(name)
	surf = _load_icon(icon) if icon is not None else None

	def _spawn(game, x: int, y: int, radius: int):
		try:
			game.water_system.add_particle_cluster(int(x), int(y), int(radius))
		except Exception:
			pass

	return register_tool(
		key=k,
		label=name,
		color=color,
		icon=surf,
		spawn_fn=_spawn,
		kind="liquid",
	)

