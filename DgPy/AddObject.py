from __future__ import annotations

from typing import Optional, Any

import pygame

from .core import register_tool, _load_icon


def _sanitize_key(name: str) -> str:
	k = ''.join(ch.lower() if ch.isalnum() else '_' for ch in (name or 'object'))
	while '__' in k:
		k = k.replace('__', '_')
	return k.strip('_') or 'object'


def AddObject(
	name: str,
	*,
	key: Optional[str] = None,
	icon: Optional[Any] = None,
	color: tuple[int, int, int] = (194, 178, 128),
	attributes: Optional[dict] = None,
) -> str:
	"""Register a spawnable object based on Sand behavior.

	Parameters:
	- name: Display name (shown in spawn menu)
	- key: Optional unique ID; derived from name if omitted
	- icon: Surface or path to image for tile; optional
	- color: Tile placeholder color when no icon
	- attributes: Reserved for future tweaks (gravity, friction, etc.)

	Returns: the actual unique key used for the tool
	"""
	k = key or _sanitize_key(name)
	surf = _load_icon(icon) if icon is not None else None

	# Spawn function: stamp sand at position
	def _spawn(game, x: int, y: int, radius: int):
		try:
			game.sand_system.add_particle_cluster(int(x), int(y), int(radius))
		except Exception:
			pass

	return register_tool(
		key=k,
		label=name,
		color=color,
		icon=surf,
		spawn_fn=_spawn,
		kind="object",
	)

