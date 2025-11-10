from __future__ import annotations
from typing import Callable, Optional

try:
                                                
	from src import reactions as _reactions
except Exception:
	_reactions = None                                       

def AddReaction(fn: Callable[[object], None], *, priority: int = 100) -> Callable[[object], None]:
	"""Register a custom per-frame reaction.

	Usage:
		from DgPy import AddReaction

		@AddReaction(priority=50)
		def my_reaction(game):
			# game is the central ParticleGame instance
			if game.sand_system.get_particle_count() > 1000:
				# Simple example: mark first 10 sand particles as dead
				for p in game.sand_system.particles[:10]:
					setattr(p, 'dead', True)

	Or without decorator syntax:
		def tick(game): ...
		AddReaction(tick, priority=80)

	The reaction function is called every frame after built-in reactions.
	Lower priority numbers run earlier.
	"""
	if _reactions is None or not hasattr(_reactions, 'register_reaction'):
		raise RuntimeError('AddReaction: reactions system not available')
	_reactions.register_reaction(fn, priority=priority)
	return fn

__all__ = ['AddReaction']
