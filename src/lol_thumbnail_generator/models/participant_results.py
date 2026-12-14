# League of Legends Thumbnail Generator
# Copyright (C) 2026  Leonard Cohen
# https://github.com/lenny131/lol-thumbnail-generator
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
########################################################################

# Standard Library Imports

from dataclasses import dataclass

# Local Project Imports

from lol_thumbnail_generator.models.asset import Asset
from lol_thumbnail_generator.models.champion import Champion

@dataclass
class ParticipantResults:
    ''' Stores participant (player) results. '''
    game_name:str
    tagline:str
    champion: Champion
    team: str
    role: str
    kills: int
    deaths: int
    assists: int
    item1: Asset
    item2: Asset
    item3: Asset
    item4: Asset
    item5: Asset
    item6: Asset
    trinket: Asset
    role_bound_item: Asset
    cs_per_min: float
    summoner_spell1: Asset
    summoner_spell2: Asset
    primary_path: Asset
    keystone: Asset
    primary_rune1: Asset
    primary_rune2: Asset
    primary_rune3: Asset
    secondary_path: Asset
    secondary_rune1: Asset
    secondary_rune2: Asset
    shard1: Asset
    shard2: Asset
    shard3: Asset